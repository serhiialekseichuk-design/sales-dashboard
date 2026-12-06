from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Sales Analytics Dashboard", layout="wide")

st.title("Sales Analytics Dashboard")
st.caption("BusinessFlow · Synthetic sales data · 1–30 January 2026")
st.write("Compare daily revenue across three product categories.")

data_path = Path(__file__).with_name("sample_sales.csv")
try:
    sales = pd.read_csv(data_path, parse_dates=["Date"])
except FileNotFoundError:
    st.error("The sample sales file is missing.")
    st.stop()
except pd.errors.EmptyDataError:
    st.info("There are no sales records to display.")
    st.stop()

if sales.empty:
    st.info("There are no sales records to display.")
    st.stop()

product_categories = sales.columns.drop("Date").tolist()
categories = st.multiselect(
    "Product categories",
    options=product_categories,
    default=product_categories,
)

if not categories:
    st.info("Select at least one category to display sales.")
    st.stop()

selected = sales[["Date", *categories]]
total_revenue = selected[categories].sum().sum()
average_per_day = total_revenue / len(selected)

with st.container(horizontal=True):
    st.metric("Total revenue", f"${total_revenue:,.0f}", border=True)
    st.metric("Average daily revenue", f"${average_per_day:,.2f}", border=True)
    st.metric("Categories selected", len(categories), border=True)

st.subheader("Daily revenue by category")
st.line_chart(selected.set_index("Date"), x_label="Date", y_label="Revenue (USD)")

st.subheader("Sales records")
st.dataframe(selected, hide_index=True)
