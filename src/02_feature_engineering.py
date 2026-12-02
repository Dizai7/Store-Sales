# %% [markdown]
# # 02 - Feature Engineering: Added Columns (BEFORE vs AFTER)
# **Prepared by:** Fatma Emad Mesbah
#
# We add new columns to the cleaned data so we can answer time, delivery and order-size questions.
# Nothing is overwritten - the 18 cleaned columns stay as they are.
# %%
import sys, pandas as pd, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
pd.set_option("display.width", 220, "display.max_columns", 40)
df = pd.read_csv(CLEAN, parse_dates=["Order Date", "Ship Date"], dtype={"Postal Code": str})
before_cols = list(df.columns)
print("BEFORE -> columns:", len(before_cols))
print(df.iloc[:3, :10].to_string(index=False))
table_png(df, "before_enrichment.png", "BEFORE adding columns (cleaned data)", max_rows=4, max_cols=9)
# %% [markdown]
# ## Time columns (from Order Date)
# %%
df["Order Year"] = df["Order Date"].dt.year
df["Order Quarter"] = "Q" + df["Order Date"].dt.quarter.astype(str)
df["Order Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Year-Month"] = df["Order Date"].dt.strftime("%Y-%m")
df["Order Weekday"] = df["Order Date"].dt.day_name()
print(df[["Order Date", "Order Year", "Order Quarter", "Order Month", "Month Name", "Year-Month", "Order Weekday"]].head(4).to_string(index=False))
# %% [markdown]
# ## Delivery columns
# `Shipping Days` = Ship Date - Order Date. `Delivery Speed` groups it: 0 = Same Day, 1-3 = Fast, 4-5 = Standard, 6+ = Slow.
# %%
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Delivery Speed"] = pd.cut(df["Shipping Days"], [-1, 0, 3, 5, 99], labels=["Same Day", "Fast (1-3d)", "Standard (4-5d)", "Slow (6d+)"])
print(df["Delivery Speed"].value_counts().reindex(["Same Day", "Fast (1-3d)", "Standard (4-5d)", "Slow (6d+)"]).to_string())
# %% [markdown]
# ## Order-size columns
# * `Order Sales` = total sales of the whole order, `Items In Order` = number of lines in it.
# * `Sales Tier` = size of each line: Small < 50, Medium 50-250, Large 250-1000, Very Large 1000+.
# * `Is Outlier` = line above the IQR fence (Q3 + 1.5 x IQR). These rows are kept, only flagged.
# %%
df["Order Sales"] = df.groupby("Order ID")["Sales"].transform("sum").round(2)
df["Items In Order"] = df.groupby("Order ID")["Sales"].transform("size")
df["Sales Tier"] = pd.cut(df["Sales"], [0, 50, 250, 1000, np.inf], labels=["Small (<50)", "Medium (50-250)", "Large (250-1000)", "Very Large (1000+)"])
q1, q3 = df["Sales"].quantile([.25, .75])
df["Is Outlier"] = df["Sales"] > q3 + 1.5 * (q3 - q1)
print(df["Sales Tier"].value_counts().sort_index().to_string())
print("Outlier rows:", int(df["Is Outlier"].sum()))
# %% [markdown]
# ## BEFORE vs AFTER
# %%
new_cols = [c for c in df.columns if c not in before_cols]
print(f"BEFORE: {len(before_cols)} columns | AFTER: {df.shape[1]} columns | added {len(new_cols)}:")
print(new_cols)
assert len(df) == 9799 and df["Sales"].sum().round(2) == 2261255.18
view = df[new_cols].copy()
view.insert(0, "Order ID", df["Order ID"])
table_png(view, "after_enrichment.png", "AFTER - the 12 added columns", max_rows=4, max_cols=9)
# %%
out = df.copy()
for c in ["Order Date", "Ship Date"]:
    out[c] = out[c].dt.strftime("%Y-%m-%d")
out.to_csv(ENRICHED, index=False)
pd.DataFrame({"New column": new_cols, "Meaning": [
    "Year of the order", "Quarter (Q1-Q4)", "Month number", "Month short name", "Year-Month key for trends", "Day of week of the order",
    "Days between order and shipping", "Delivery speed group", "Total sales of the whole order", "Number of lines in the order",
    "Size group of the line", "Flag: unusually large sale"]}).to_csv(ROOT / "data" / "processed" / "added_columns_dictionary.csv", index=False)
print("Saved:", ENRICHED.relative_to(ROOT), out.shape)
