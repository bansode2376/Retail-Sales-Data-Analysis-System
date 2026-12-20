import sqlite3

#connect to database
connection = sqlite3.connect("database/sales.db")
cursor = connection.cursor()

#Retrive all sales records 
cursor.execute("SELECT * FROM sales")

records = cursor.fetchall()

#display records
print("TOTAL RECORDS:", len(records))
print("\nSALES DATA:")

for record in records:
    print(record)

connection.close()