# Retail Sales Data Analysis System

A Python-based retail sales analysis application that stores, analyses, and visualises sales data using SQLite, Pandas, and Matplotlib.

## Project Overview

This project was developed to practise Python programming, SQL, database management, data analysis, and data visualisation through a practical retail business use case.

The application reads sales records from a CSV file, stores them in an SQLite database, performs sales analysis, and generates charts and business reports.

## Features

- Read sales data from a CSV file.
- Store sales records in an SQLite database.
- View all sales transactions.
- Generate an overall sales summary.
- Analyse revenue product-wise.
- Analyse revenue category-wise.
- Analyse sales date-wise.
- Perform data analysis using Pandas.
- Generate product revenue charts.
- Visualise category revenue using a pie chart.
- Generate a business sales report.

## Technologies Used

- Python 3.12
- SQLite
- Pandas
- Matplotlib
- CSV

## Project Structure

```text
Retail_sales_analysis/
│
├── data/
│   └── sales_data.csv
│
├── database/
│   └── sales.db
│
├── reports/
│   ├── product_sales.png
│   ├── category_sales.png
│   └── sales_report.txt
│
├── src/
│   ├── load_data.py
│   ├── database_setup.py
│   ├── view_sales.py
│   ├── sales_summary.py
│   ├── sales_by_product.py
│   ├── sales_by_category.py
│   ├── sales_by_date.py
│   ├── sales_analysis.py
│   ├── sales_charts.py
│   ├── sales_category_chart.py
│   └── sales_report.py
│
├── main.py
└── README.md
```

## Installation

Make sure Python 3.12 or a compatible version is installed.

Install the required libraries:

```bash
pip install pandas matplotlib
```

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

```bash
python main.py
```

4. Select an option from the application menu.

## Application Menu

1. View All Sales
2. Overall Sales Summary
3. Product-wise Analysis
4. Category-wise Analysis
5. Date-wise Analysis
6. Generate Sales Charts
7. Generate Business Report
8. Exit

## Project Purpose

The purpose of this project is to develop practical skills in Python, SQL, database management, data analysis, and data visualisation by building a working retail sales analysis application.

## Author

Vansh Bansode