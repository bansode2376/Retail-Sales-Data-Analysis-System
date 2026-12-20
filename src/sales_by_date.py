import sqlite3

#connect to database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

# Date-Wise sales analysis
cursor.execute("""
SELECT
    date,
    SUM(quantity),
    SUM(quantity*unit_price)
FROM sales
GROUP BY date
ORDER BY date ASC
""")

records = cursor.fetchall()

print("DATE-WISE SALES REPORT")
print("-------------------------")

for record in records:
    print("date:",record[0])
    print("Units Sold:",record[1])
    print("Revenue: Rs",record[2])
    print("-----------------------------")

connection.close()