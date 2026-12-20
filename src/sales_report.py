import pandas as pd

#read sales data
data = pd.read_csv("data/sales_data.csv")

#calculate revenue
data["revenue"] = data["quantity"] * data["unit_price"]

#calculate summary
total_transactions = len(data)
total_units=data["quantity"].sum()
total_revenue=data["revenue"].sum()

#find top-selling product by revenue
product_sales = data.groupby("product_name")["revenue"].sum()
top_product = product_sales.idxmax()
top_revenue = product_sales.max()

#create report
report = open("reports/sales_report.txt","w")

report.write("RETAIL SALES BUSINESS REPORT\n")
report.write("========================\n\n")

report.write(f"Total Transaction: {total_transactions}\n")
report.write(f"Total Units Sold: {total_units}\n")
report.write(f"Total Revenue: Rs {total_revenue}\n\n")

report.write("TOP PRODUCT BY REVENUE\n")
report.write("------------------\n")
report.write(f"Product: {top_product}\n")
report.write(f"Revenue: rs {top_revenue}\n")

report.close()

print("Sales report generated successfully!")