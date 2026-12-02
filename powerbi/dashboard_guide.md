# Power BI dashboard guide
*Prepared by Salma Mohamed El-Sayed Hamed*

The Python preview is in `dashboard/store_sales_dashboard.html` and `images/dashboard_overview.png`.
To build the real `.pbix`: Get Data > Text/CSV > `data/processed/superstore_enriched.csv` (or run `PowerQuery_cleaning.m` on the raw file), add the measures from `DAX_measures.dax`, then:

| Visual | Fields | Answers |
|---|---|---|
| 6 KPI cards | Total Sales, Orders, Customers, Avg Order Value, Avg Shipping Days, YoY Growth % | Overall health |
| Line chart | Year-Month, Total Sales | Q1, Q2 trend and seasonality |
| Bar chart | Category, Sub-Category, Total Sales | Q3 |
| Bar chart + map | Region, State, Total Sales | Q4, Q5 |
| Bar chart | Segment, Total Sales | Q7 |
| Bar chart | Ship Mode, Avg Shipping Days | Q10 |
| Slicers | Order Year, Region, Category, Segment | Interactive filtering |
