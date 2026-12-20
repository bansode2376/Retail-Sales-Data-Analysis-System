import sqlite3
import csv
# File locations
csv_path = "data/sales_data.csv"
db_path = "database/sales.db"

#connect to SQlite database
connection = sqlite3.connect(db_path)

cursor = connection.cursor()

#create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    transaction_id INTEGER PRIMARY KEY,
    date TEXT,
    product_name TEXT,
    category TEXT,
    quantity INTEGER,
    unit_price REAL
)
""")

connection.commit()

print("Sales Table Created Successfully!")

#Read CSV and insert records
with open(csv_path,"r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT OR REPLACE INTO sales
        VALUES (?,?,?,?,?,?)
        """,(
            int(row["transaction_id"]),
            row["date"],
            row["product_name"],
            row["category"],
            int(row["quantity"]),
            float(row["unit_price"])
        ))

#save changes
connection.commit()

print("Database created successfully!")
print("Sales records inserted:", cursor.execute(
    "SELECT COUNT(*) FROM sales"
).fetchone()[0])

connection.close()