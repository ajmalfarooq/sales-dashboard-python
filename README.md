# Sales Dashboard (Python)

A Python-based data analysis project that generates key performance indicators (KPIs), visualizations, and business insights from sales data.

## Author
Ajmal Farooq

## Project Overview
This project analyzes monthly sales data using Python. It calculates important business metrics and generates visualizations to help understand sales performance, profit trends, and overall business insights.

## Features
- Sales data analysis using pandas
- KPI calculations:
  - Total Sales
  - Total Profit
  - Total Orders
  - Average Sales
- Monthly performance insights
- Profit Margin (%) calculation
- Sales Growth (%) analysis
- Data visualization:
  - Bar chart (Sales)
  - Line chart (Profit trend)
  - Pie chart (Sales share)
  - Histogram (Sales distribution)
- Automatic report generation (sales_report.txt)

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- CSV (data source)

## Project Structure
sales-dashboard-python/
│
├── main.py
├── sales_data.csv
├── sales_report.txt
├── monthly_sales_bar.png
├── monthly_profit_line.png
├── orders_pie_chart.png
├── sales_histogram.png
└── README.md

## Output

### Monthly Sales Performance
![Sales Bar Chart](monthly_sales_bar.png)

### Profit Trend
![Profit Line Chart](monthly_profit_line.png)

### Sales Share by Month
![Pie Chart](orders_pie_chart.png)

### Sales Distribution
![Histogram](sales_histogram.png)

## How to Run the Project

1. Install required libraries:
pip install pandas matplotlib

2. Run the script:
python main.py

## Key Insights
- Highest sales were recorded in June
- Lowest sales were recorded in March
- Sales show fluctuations across months
- Profit margins remain stable (around 25%–30%)
- Business shows overall growth trend with some variations

## Purpose
This project demonstrates practical skills in:
- Data analysis
- Data visualization
- Problem-solving
- Python programming

It is designed as a portfolio project to showcase real-world data handling and reporting skills.

## Future Improvements
- Add interactive dashboard using Streamlit
- Include more datasets for deeper analysis
- Add user input features
- Deploy as a web application
