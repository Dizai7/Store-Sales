# Store Sales Dataset Analysis
**DEPI - Rowad Masr Al-Raqmeya (Digital Pioneers of Egypt) | Data Analyst track | Graduation project**

Goal: clean the Superstore sales data, add useful columns, answer the questions a store manager would ask, and show the answers in a dashboard.

## Team
| Member | Role | Part of the project |
|---|---|---|
| **Mohamed Reda Mohamed Abu Omar** | Team Leader | Planning, GitHub repo, data understanding (`00`), integration, intro/conclusion of the presentation |
| **Elham Ahmed Mohamed** | Data Cleaning | Cleaning & preprocessing, before/after (`01`), Power Query script |
| **Fatma Emad Mesbah** | Feature Engineering & Analysis | Added columns before/after (`02`), analysis questions and answers (`03`) |
| **Salma Mohamed El-Sayed Hamed** | Dashboard & Reporting | Dashboard + KPIs + DAX (`04`), final report and slides |

## Project phases (from the project idea sheet)
| Week | Phase | Deliverable | Where |
|---|---|---|---|
| 1 | Cleaning & preprocessing | Cleaned dataset + notebook | `data/processed/superstore_cleaned.csv`, `notebooks/01_data_preprocessing.ipynb` |
| 2 | Analysis questions | Questions + answers | `docs/analysis_questions_and_answers.md`, `notebooks/03_analysis_questions.ipynb` |
| 3 | Dashboard | Dashboard | `dashboard/store_sales_dashboard.html`, `powerbi/` |
| 4 | Final presentation | Report + slides | `reports/final_report.md`, `reports/Store_Sales_Presentation.pptx` |

## Data BEFORE vs AFTER cleaning
| | Before | After |
|---|---|---|
| Rows | 9,800 | 9,799 |
| Missing cells | 11 (Postal Code) | 0 |
| Duplicate rows | 1 | 0 |
| Postal Code | decimal number (leading zeros lost) | 5-digit text |
| Order / Ship Date | text `dd/mm/yyyy` | real dates |
| Product Name | 251 names with hidden spaces | standardised |
| Sales | up to 4 decimals | 2 decimals |

![before](images/before_cleaning_issues.png)
![after](images/after_cleaning_same_rows.png)

## Added columns BEFORE vs AFTER (18 -> 30 columns)
Order Year, Order Quarter, Order Month, Month Name, Year-Month, Order Weekday, Shipping Days, Delivery Speed, Order Sales, Items In Order, Sales Tier, Is Outlier (meaning in `data/processed/added_columns_dictionary.csv`).

![before](images/before_enrichment.png)
![after](images/after_enrichment.png)

## Project roadmap (one-slide summary)
![roadmap](reports/Store_Sales_Roadmap.png)

## Key findings
* Sales grew from $480K (2015) to $722K (2018), +51% in 3 years; 2018 grew 20.3% over 2017.
* Strong seasonality: top months are Nov, Dec, Sep; the weakest is Feb. Q4 alone brings 39% of yearly sales.
* Technology leads with 36.6% of sales, then Furniture (32.2%) and Office Supplies (31.2%). Top sub-categories: Phones, Chairs, Storage; the weakest is Fasteners.
* West is the top region (31.4%) and South the lowest (17.2%). Top states: California, New York, Texas; the top 5 states give 52% of sales.
* Consumer is the biggest segment (50.8% of sales). Sales per customer are similar across segments (2,807 to 2,917).
* The top customer is Sean Miller ($25,043). The top 20% of customers bring 48% of sales, which is less concentrated than the classic 80/20 rule, and no single customer brings more than 1.1% of sales.
* Average order value is $459 (median $152). The 'Very Large' lines are only 4.7% of lines but bring 43% of sales.

## Dashboard preview
![dashboard](images/dashboard_overview.png)

## Notes and limitations
* Tools: the cleaning steps are provided as a Power Query script and the measures as DAX in `powerbi/`; the notebooks and dashboard preview were built in Python. See `powerbi/dashboard_guide.md` for the Power BI page layout.
* The dataset has no value for the 11 missing postal codes (Burlington, VT), so we used the city's ZIP code 05401.
* 32 Product IDs carry more than one product name in the source data; we kept them and analyse by Product Name / Sub-Category.
* Outliers (1,145 large sales lines) were kept and flagged, not removed.
* The data has only Sales (no cost or profit), so profitability cannot be analysed.

## How to run
```
pip install -r requirements.txt
python src/00_data_understanding.py   # then 01, 02, 03, 04, 05 in order
```
Source data: `data/raw/Superstore Sales Dataset.csv` (provided by the initiative).
