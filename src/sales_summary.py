import sqlite3

#connect to database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

#calculate sales summary
cursor.execute("""
SELECT
    COUNT(*),
    SUM(quantity),
    SUM(quantity*unit_price)
FROM sales
""")

summary = cursor.fetchone()

print("SALES SUMMARY")
print("---------------------")
print("Total Transactions:",summary[0])
print("Total Units Sold:",summary[1])
print("Total Revenue: Rs",summary[2])

connection.close()