# %% [markdown]
# # 00 - Data Understanding (raw data, BEFORE cleaning)
# **Prepared by:** Mohamed Reda Mohamed Abu Omar (Team Leader)
#
# **Project:** Store Sales Dataset Analysis - DEPI "Rowad Masr Al-Raqmeya" / Junior Data Analyst track
#
# Goal of this notebook: get to know the raw file before touching it, and record every problem
# we find so the cleaning team member (Elham) has a clear list.
# %%
import sys, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
pd.set_option("display.width", 200, "display.max_columns", 30)
raw = pd.read_csv(RAW)
print("Shape (rows, columns):", raw.shape)
raw.head()
# %%
print(raw.head(5).to_string())
table_png(raw, "before_cleaning_head.png", "RAW data - first rows (before cleaning)", max_rows=6, max_cols=9)
# %%
print(raw.dtypes.to_string())
print()
print("Missing values per column:")
print(raw.isna().sum()[lambda s: s > 0].to_string())
# %% [markdown]
# ### Column dictionary
# | Column | Meaning |
# |---|---|
# | Row ID | Row number |
# | Order ID / Order Date / Ship Date / Ship Mode | The order and how/when it shipped |
# | Customer ID / Customer Name / Segment | Who bought (Consumer, Corporate, Home Office) |
# | Country / City / State / Postal Code / Region | Where it was delivered |
# | Product ID / Category / Sub-Category / Product Name | What was sold |
# | Sales | Sales amount (USD) for that order line |
# %%
print("Unique values per column:")
print(raw.nunique().to_string())
print()
print(raw["Sales"].describe().round(2).to_string())
# %%
dup = raw.drop(columns="Row ID").duplicated().sum()
pid = raw.groupby("Product ID")["Product Name"].nunique()
issues = pd.DataFrame([
    ("Missing Postal Code", "Postal Code", int(raw["Postal Code"].isna().sum()), "All 11 rows are Burlington, Vermont"),
    ("Exact duplicate rows (ignoring Row ID)", "all", int(dup), "Same order line recorded twice"),
    ("Postal Code stored as decimal number", "Postal Code", int(raw["Postal Code"].notna().sum()), "Leading zeros lost (e.g. 5401 instead of 05401)"),
    ("Dates stored as text (dd/mm/yyyy)", "Order Date, Ship Date", len(raw) * 2, "Cannot sort/filter by time until converted"),
    ("Product Name with double / non-breaking spaces", "Product Name", int(raw["Product Name"].str.contains(r"\s{2,}|\xa0", regex=True).sum()), "Hidden spaces break grouping and matching"),
    ("Sales with more than 2 decimals", "Sales", int((raw["Sales"].round(2) != raw["Sales"]).sum()), "Currency should have 2 decimals"),
    ("Product ID mapped to several names", "Product ID", int((pid > 1).sum()), "Known data-source quirk - documented, not changed"),
    ("Constant column", "Country", 1, "Only 'United States' - kept, no analysis value"),
], columns=["Issue", "Column(s)", "Rows / items affected", "Comment"])
print(issues.to_string(index=False))
issues.to_csv(ROOT / "data" / "processed" / "data_issues_found.csv", index=False)
# %% [markdown]
# ### Project plan and team split (agreed with the coach)
# | Phase | Deliverable | Owner |
# |---|---|---|
# | Week 1 - Cleaning & preprocessing | Cleaned dataset + preprocessing notebook | Elham Ahmed Mohamed |
# | Week 1/2 - Added columns (feature engineering) | Enriched dataset | Fatma Emad Mesbah |
# | Week 2 - Analysis questions | Questions + answers | Fatma Emad Mesbah |
# | Week 3 - Dashboard | Dashboard + KPIs + DAX | Salma Mohamed El-Sayed Hamed |
# | Week 4 - Final report & presentation | Report + slides | Salma (report/slides) + Mohamed (intro, integration, GitHub) |
# %%
BUSINESS_QUESTION = ("Which categories, regions, customer segments and time periods drive the store's sales, "
                     "and where are the opportunities to grow?")
print("Main business question:", BUSINESS_QUESTION)
