import pandas as pd
import matplotlib.pyplot as plt

#read sales data
data = pd.read_csv("data/sales_data.csv")

#calculate revenue
data["revenue"] = data["quantity"] * data["unit_price"]

#product-wise revenue
product_sales = data.groupby("product_name")["revenue"].sum()

#create bar chart
plt.figure(figsize=(10,5))
product_sales.plot(kind="bar")

plt.title("Revenue by product")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs)")
plt.xticks(rotation=45)
plt.tight_layout()

#save chart
plt.savefig("reports/product_sales.png")

#Display chart
plt.show()