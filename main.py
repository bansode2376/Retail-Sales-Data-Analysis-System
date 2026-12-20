# ======================================
# RETAIL SALES DATA ANALYSIS SYSTEM
# Project Entry Point
# ======================================

# Display project information
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, base_dir)
sys.path.insert(0, os.path.join(base_dir,"src"))

print("="*45)
print("     RETAIL SALES ANALYSIS SYSTEM")
print("="*45)

print("\nProject Status: Ready")
print("Database: SQLite")
print("Data Analysis: Pandas")
print("Visualisation: Matplotlib")

print("\nSystem initialisation completed!")
print("="*45)

while True:
    print("\n=========== MAIN MENU ============")
    print("1.View All Sales")
    print("2.Overall Sales Summary")
    print("3.Product-wise Analysis")
    print("4.Category-wise analysis")
    print("5.Date-wise Analysis")
    print("6.Generate Sales Charts")
    print("7.GenerateBusiness Report")
    print("8.Exit")
    choice = input("\nEnter your choice:")
    if choice == "1":
        print("/nOpening Sales Records..")
        import view_sales
    elif choice == "2":
        print("\nOpening Sales Summary..")
        import sales_summary
    elif choice == "3":
        print("\nOpening Product Analysis..")
        import sales_by_product
    elif choice == "4":
        print("\nOpening Category Analysis..")
        import sales_by_category
    elif choice == "5":
        print("\nOpening Date Analysis..")
        import sales_by_date
    elif choice == "6":
        print("\nGenerating Sales Charts..")
        import sales_charts
    elif choice == "7":
        print("\nGenerating Business Report..")
        import sales_report
    elif choice == "8":
        print("\nThank you for using Retail Sales Analysos System!")
        break
    else:
        print("\nInvalid Choice! please try again.")