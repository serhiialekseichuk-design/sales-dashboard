# Sales Analytics Dashboard · BusinessFlow

This Streamlit demo uses Python, Pandas and NumPy to explore 30 days of synthetic January 2026 sales. The sidebar filters Electronics, Clothing and Products. The dashboard shows total revenue, the average per day, a daily trend chart and the underlying records.

[Open the interactive demo](https://sales-dashboard-mkjcfuw4jdmbbssftbvfzw.streamlit.app/) · [View the portfolio page](https://serhiialekseichuk-design.github.io/sales-analytics-dashboard-portfolio/)

## Example

![Sales and daily trend for the Electronics category](dashboard-electronics.png)

With every category selected, the demo shows **$26,885** in total revenue. Select **Electronics** in the sidebar to see **$9,253** across the same 30 days. The figure above shows the daily average to two decimal places. The app displays whole-dollar averages.

## Run locally

Clone the repository, open a terminal in its folder and run the following commands with Python installed.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The application generates its own sample data when it starts. The deployment uses the same category filters and generated records.

The default view, Electronics-only view and empty-selection warning were checked with Streamlit 1.61.1.
