import pandas as pd

# Read CSv data
data = pd.read_csv("data/sales_data.csv")

#calculate revenue for each transaction
data["revenue"] = data["quantity"]*data["unit_price"]

#Display sales data
print("SALES DATA")
print(data)

#display basic statistics
print("\nSALES STATISTICS")
print("-----------------")

print("Total Transactions:",len(data))
print("Total Units Sold:",data["quantity"].sum())
print("Total Revenue: Rs",data["revenue"].sum())

#product-wise revenue
print("\nPRODUCT-WISE REVENUE")
print(data.groupby("product_name")["revenue"].sum())