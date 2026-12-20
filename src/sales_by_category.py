import sqlite3

#connect to database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

#category-wise sales analysis
cursor.execute("""
SELECT
    category,
    SUM(quantity),
    SUM(quantity*unit_price)
FROM sales
GROUP BY category
ORDER BY SUM(quantity*unit_price)DESC
""")

records = cursor.fetchall()

print("CATEGORY-WISE SALES REPORT")
print("---------------------")

for record in records:
    print("Category:",record[0])
    print("Units Sold:",record[1])
    print("Revenue: Rs",record[2])
    print("--------------------------")

connection.close()