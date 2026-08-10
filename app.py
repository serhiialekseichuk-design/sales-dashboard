import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Дашборд Продаж", page_icon="📊", layout="wide")

st.title("📊 Интерактивный Дашборд Аналитики")
st.write("Пример дашборда для отслеживания ключевых показателей.")

st.sidebar.header("⚙️ Фильтры")
categories = st.sidebar.multiselect(
    "Выберите категории товаров:",
    options=["Электроника", "Одежда", "Продукты"],
    default=["Электроника", "Одежда", "Продукты"]
)

np.random.seed(42)
dates = pd.date_range(start="2026-01-01", periods=30, freq="D")
df = pd.DataFrame({
    "Дата": dates,
    "Электроника": np.random.randint(100, 500, size=30),
    "Одежда": np.random.randint(50, 300, size=30),
    "Продукты": np.random.randint(200, 600, size=30)
})

if categories:
    total_sales = df[categories].sum().sum()
    avg_daily = int(df[categories].mean().sum())

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Выручка всего", f"${total_sales:,}")
    col2.metric("📈 Средняя выручка в день", f"${avg_daily:,}")
    col3.metric("📦 Выбрано категорий", len(categories))

    st.divider()

    st.subheader("📈 Динамика продаж по категориям")
    st.line_chart(df.set_index("Дата")[categories])

    st.subheader("📄 Исходные данные")
    st.dataframe(df[["Дата"] + categories], use_container_width=True)
else:
    st.warning("⚠️ Пожалуйста, выберите хотя бы одну категорию на боковой панели.")
