
# Retail Sales Data Analysis System

A Python-based retail sales analysis project with a web dashboard for analysing sales transactions, tracking revenue, and generating business insights.

## Features

### Python Analysis
- Load and process retail sales data.
- Store sales records in SQLite.
- Perform product-wise sales analysis.
- Perform category-wise sales analysis.
- Analyse daily sales performance.
- Generate sales charts and reports.
- Interactive command-line menu.

### Web Dashboard
- Professional dark-themed dashboard.
- Total revenue, transaction and units-sold metrics.
- Average order value calculation.
- Date-range filtering.
- Interactive sales trend chart.
- Category revenue distribution chart.
- Product search and sorting.
- Best-performing product identification.
- Highest-revenue category identification.
- Recent transaction history.
- Filtered CSV report export.

## Technologies Used

- Python
- Flask
- SQLite
- Pandas
- Matplotlib
- HTML
- CSS
- JavaScript
- Chart.js
- Git and GitHub

## Project Structure

```text
Retail_sales_analysis/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sales_data.csv
│
├── database/
│   └── sales.db
│
├── reports/
│
├── src/
│   ├── load_data.py
│   ├── database_setup.py
│   ├── sales_analysis.py
│   ├── sales_summary.py
│   ├── sales_by_product.py
│   ├── sales_by_category.py
│   ├── sales_by_date.py
│   ├── sales_charts.py
│   └── sales_report.py
│
├── templates/
│   └── dashboard.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── dashboard.js
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/bansode2376/Retail-Sales-Data-Analysis-System.git
```

2. Navigate into the project directory:

```bash
cd Retail-Sales-Data-Analysis-System
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Web Dashboard

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Run the Command-Line Application

```bash
python main.py
```

## Project Objective

This project was developed to gain practical experience in Python programming, data analysis, database management, data visualization and web application development.

It demonstrates how retail transaction data can be converted into meaningful business insights through analytical tools and an interactive dashboard.

## Author

Vansh Bansode

GitHub: https://github.com/bansode2376
