
from flask import Flask, render_template, request, Response
import sqlite3
import csv
import io
from pathlib import Path
from datetime import datetime

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "sales.db"


def get_db_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def get_date_filter(start_date, end_date):
    conditions = []
    params = []

    if start_date:
        conditions.append("date >= ?")
        params.append(start_date)

    if end_date:
        conditions.append("date <= ?")
        params.append(end_date)

    where_clause = ""
    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    return where_clause, params


def validate_date(value):
    if not value:
        return True

    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


@app.route("/")
def dashboard():

    start_date = request.args.get("start_date", "").strip()
    end_date = request.args.get("end_date", "").strip()

    error = None

    if not validate_date(start_date) or not validate_date(end_date):
        error = "Please enter valid dates."
    elif start_date and end_date and start_date > end_date:
        error = "End date cannot be earlier than start date."

    if error:
        start_date = ""
        end_date = ""

    where_clause, params = get_date_filter(start_date, end_date)

    connection = get_db_connection()

    # KPI metrics
    metrics = connection.execute(f"""
        SELECT
            COUNT(*) AS total_transactions,
            COALESCE(SUM(quantity), 0) AS total_units,
            COALESCE(SUM(quantity * unit_price), 0) AS total_revenue,
            COALESCE(AVG(quantity * unit_price), 0) AS average_order_value
        FROM sales
        {where_clause}
    """, params).fetchone()

    # Product performance
    products = connection.execute(f"""
        SELECT
            CASE
                WHEN LOWER(product_name) = 'headphnes'
                    THEN 'Headphones'
                ELSE product_name
            END AS product_name,
            SUM(quantity) AS total_quantity,
            SUM(quantity * unit_price) AS revenue
        FROM sales
        {where_clause}
        GROUP BY product_name
        ORDER BY revenue DESC
    """, params).fetchall()

    # Category performance
    categories = connection.execute(f"""
        SELECT
            CASE
                WHEN LOWER(category) IN ('acessories', 'accessories')
                    THEN 'Accessories'
                ELSE category
            END AS category_name,
            SUM(quantity * unit_price) AS revenue
        FROM sales
        {where_clause}
        GROUP BY category_name
        ORDER BY revenue DESC
    """, params).fetchall()

    # Daily sales trend
    sales_trend = connection.execute(f"""
        SELECT
            date,
            SUM(quantity * unit_price) AS revenue
        FROM sales
        {where_clause}
        GROUP BY date
        ORDER BY date
    """, params).fetchall()

    # Recent transactions
    recent_sales = connection.execute(f"""
        SELECT
            transaction_id,
            date,
            CASE
                WHEN LOWER(product_name) = 'headphnes'
                    THEN 'Headphones'
                ELSE product_name
            END AS product_name,
            CASE
                WHEN LOWER(category) IN ('acessories', 'accessories')
                    THEN 'Accessories'
                ELSE category
            END AS category,
            quantity,
            unit_price,
            quantity * unit_price AS total
        FROM sales
        {where_clause}
        ORDER BY date DESC, transaction_id DESC
        LIMIT 8
    """, params).fetchall()

    connection.close()

    best_product = products[0] if products else None
    top_category = categories[0] if categories else None

    return render_template(
        "dashboard.html",
        metrics=metrics,
        products=products,
        categories=categories,
        sales_trend=sales_trend,
        recent_sales=recent_sales,
        best_product=best_product,
        top_category=top_category,
        start_date=start_date,
        end_date=end_date,
        error=error
    )


@app.route("/export-csv")
def export_csv():

    start_date = request.args.get("start_date", "").strip()
    end_date = request.args.get("end_date", "").strip()

    if not validate_date(start_date) or not validate_date(end_date):
        return "Invalid date format.", 400

    if start_date and end_date and start_date > end_date:
        return "End date cannot be earlier than start date.", 400

    where_clause, params = get_date_filter(start_date, end_date)

    connection = get_db_connection()

    sales = connection.execute(f"""
        SELECT
            transaction_id,
            date,
            CASE
                WHEN LOWER(product_name) = 'headphnes'
                    THEN 'Headphones'
                ELSE product_name
            END AS product_name,
            CASE
                WHEN LOWER(category) IN ('acessories', 'accessories')
                    THEN 'Accessories'
                ELSE category
            END AS category,
            quantity,
            unit_price,
            quantity * unit_price AS total
        FROM sales
        {where_clause}
        ORDER BY date ASC, transaction_id ASC
    """, params).fetchall()

    connection.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Transaction ID",
        "Date",
        "Product",
        "Category",
        "Quantity",
        "Unit Price",
        "Total"
    ])

    for sale in sales:
        writer.writerow([
            sale["transaction_id"],
            sale["date"],
            sale["product_name"],
            sale["category"],
            sale["quantity"],
            sale["unit_price"],
            sale["total"]
        ])

    response = Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv"
    )

    response.headers["Content-Disposition"] = (
        "attachment; filename=retail_sales_report.csv"
    )

    return response


if __name__ == "__main__":
    app.run(debug=True)
