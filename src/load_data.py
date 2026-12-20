import csv
# Define the Location of our Sales Dataset
file_path = "data/sales_data.csv"
total_revenue = 0
total_units = 0

#open the CSV File
with open(file_path,"r") as file:

    #read the CSV data
    reader = csv.DictReader(file)

    #Disply column names
    print("Dataset Columns:")
    print(reader.fieldnames)

    print("\nSales Records:")

    # Display each transaction
    for row in reader:
        print(
            row["transaction_id"],
            row["product_name"],
            row["quantity"],
            row["unit_price"]    
        )
        quantity = int(row["quantity"])
        price = int(row["unit_price"])

        total_revenue += quantity * price
        total_units +=quantity

        #Display final summary (outside the loop)
    print("\nTotal Units Solds:", total_units)
    print("Total Revenue: Rs", total_revenue)        