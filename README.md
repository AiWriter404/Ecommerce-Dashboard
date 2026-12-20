# E-commerce Sales Dashboard

An interactive Streamlit dashboard for analyzing cleaned e-commerce sales data. Upload the cleaned CSV file to view key metrics and sales charts.

## Live App
https://ecommerce-dashboard-umer.streamlit.app

## Dashboard Preview
![Dashboard](dashboard.png)

## Key Metrics
- Total Sales: 8,887,208.89
- Total Orders: 18,532
- Total Customers: 4,338
- Total Products: 3,665

## Features
- Upload cleaned CSV file
- KPI cards for sales, orders, customers, and products
- Monthly sales trend chart
- Top 10 products by sales
- Top 10 countries by sales (excluding United Kingdom)
- Data preview table

## Tech Stack
- Python
- Pandas
- Streamlit

## Dataset
Cleaned dataset is available on Kaggle:
https://www.kaggle.com/datasets/muhammadumer7804/ecommerce-cleaned-dataset

## How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
