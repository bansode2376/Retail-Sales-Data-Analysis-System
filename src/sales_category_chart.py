import pandas as pd
import matplotlib.pyplot as plt

#read sales data
data = pd.read_csv("data/sales_data.csv")

#calculate revenue
data["revenue"] = data["quantity"] * data["unit_price"]

#category-wise revenue
category_sales = data.groupby("category")["revenue"].sum()

#create pie chart
plt.figure(figsize=(7,7))
category_sales.plot(kind="pie",autopct="%1.1f%%")

plt.title("revenue by category")
plt.ylabel("")

#save chart
plt.savefig("reports/category_sales.png")

#display chart
plt.show()