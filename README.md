# Sales Analytics Dashboard

## Project Overview

A Streamlit dashboard for a sales or operations team that needs a quick look at daily revenue. It uses 30 days of synthetic sales to demonstrate a filterable report for three product categories.

[Open the live dashboard](https://sales-dashboard-mkjcfuw4jdmbbssftbvfzw.streamlit.app/) · [View the portfolio page](https://serhiialekseichuk-design.github.io/sales-analytics-dashboard-portfolio/)

## Technologies

Python runs the application, Pandas reads the [sample CSV](sample_sales.csv) and aggregates revenue, and Streamlit renders the controls, chart and data table.

## Functionality

- Select any combination of **Electronics**, **Clothing** and **Products**.
- Compare total revenue, daily average revenue and the number of categories selected.
- Read the same filtered data in the daily chart and table. Use Streamlit's built-in table controls to inspect or download the rows.
- Clear the selection to see the empty-state message.

## Dataset and Verified Results

The bundled CSV covers **1–30 January 2026** in USD. It preserves the values from the original seeded demo. Daily average revenue divides the selected total by the 30 displayed days.

- **All categories:** $26,885 total, $896.17 per day.
- **Electronics:** $9,253 total, $308.43 per day.

These figures are from synthetic data. The dashboard is designed for category exploration and does not connect to a live sales system.

## Business Value

A team can compare product groups, spot unusual days and inspect the underlying rows during the same review. The small reference dataset makes it easy for a reviewer to trace each KPI to its input.

## How to Run

Use Python 3.12 or later. From a clone of this repository, create and activate a virtual environment and run the following commands.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The app reads `sample_sales.csv` next to `app.py`. To wake the public demo after a period of inactivity, use Streamlit's on-page wake button if it appears.

## Screenshots

![Desktop dashboard with all three product categories and total revenue of $26,885](dashboard-desktop.jpg)

[Mobile dashboard with the Electronics filter and $9,253 in revenue](dashboard-mobile.jpg)
