import pandas as pd
import streamlit as st

st.set_page_config(page_title="E-commerce Dashboard", layout="wide")
st.title("E-commerce Sales Dashboard")

uploaded_file = st.file_uploader("Upload cleaned CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    total_sales = df['TotalPrice'].sum()
    total_orders = df['InvoiceNo'].nunique()
    total_customers = df['CustomerID'].nunique()
    total_products = df['StockCode'].nunique()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sales", f"{total_sales:,.2f}")
    col2.metric("Total Orders", f"{total_orders:,}")
    col3.metric("Total Customers", f"{total_customers:,}")
    col4.metric("Total Products", f"{total_products:,}")

    st.subheader("Monthly Sales Trend")
    monthly_sales = df.groupby(['Year', 'Month'])['TotalPrice'].sum().reset_index()
    monthly_sales['YearMonth'] = monthly_sales['Year'].astype(str) + '-' + monthly_sales['Month'].astype(str).str.zfill(2)
    st.line_chart(monthly_sales.set_index('YearMonth')['TotalPrice'])

    st.subheader("Top 10 Products by Sales")
    top_products = df.groupby('Description')['TotalPrice'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_products)

    st.subheader("Top 10 Countries by Sales (Excluding United Kingdom)")
    top_countries = df[df['Country'] != 'United Kingdom'].groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_countries)

    st.subheader("Data Preview")
    st.dataframe(df.head(20))
else:
    st.info("Please upload the cleaned CSV file to view the dashboard.")
