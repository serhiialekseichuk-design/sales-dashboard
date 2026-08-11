import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")

st.title("📊 Interactive Analytics Dashboard")
st.write("Sample dashboard for tracking key performance indicators.")

st.sidebar.header("⚙️ Filters")
categories = st.sidebar.multiselect(
    "Select product categories:",
    options=["Electronics", "Clothing", "Products"],
    default=["Electronics", "Clothing", "Products"]
)

np.random.seed(42)
dates = pd.date_range(start="2026-01-01", periods=30, freq="D")
df = pd.DataFrame({
    "Date": dates,
    "Electronics": np.random.randint(100, 500, size=30),
    "Clothing": np.random.randint(50, 300, size=30),
    "Products": np.random.randint(200, 600, size=30)
})

if categories:
    total_sales = df[categories].sum().sum()
    avg_daily = int(df[categories].mean().sum())

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Total Revenue", f"${total_sales:,}")
    col2.metric("📈 Average Daily Revenue", f"${avg_daily:,}")
    col3.metric("📦 Categories Selected", len(categories))

    st.divider()

    st.subheader("📈 Sales by Category")
    st.line_chart(df.set_index("Date")[categories])

    st.subheader("📄 Raw Data")
    st.dataframe(df[["Date"] + categories], use_container_width=True)
else:
    st.warning("⚠️ Please select at least one category from the sidebar.")
