import sqlite3

#connect to database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

# product-wise sales analysis
cursor.execute("""
SELECT
    product_name,
    SUM(quantity),
    SUM(quantity*unit_price)
FROM sales
GROUP BY product_name
ORDER BY SUM(quantity*unit_price)DESC
""")

records =cursor.fetchall()

print("PRODUCT-WISE SALES REPORT")
print("-----------------------")

for record in records:
    print("product:",record[0])
    print("Units Sold:",record[1])
    print("Revenue: Rs",record[2])
    print("--------------------------")

connection.close()