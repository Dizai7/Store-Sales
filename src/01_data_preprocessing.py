# %% [markdown]
# # 01 - Data Cleaning & Preprocessing (BEFORE vs AFTER)
# **Prepared by:** Elham Ahmed Mohamed
#
# Week 1 deliverable: *cleaned dataset ready for analysis* + *data preprocessing notebook*.
# Every step is logged so we can explain it in the discussion. The same steps are available as a
# Power Query script in `powerbi/PowerQuery_cleaning.m` (the project tool is Power BI).
# %%
import sys, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
pd.set_option("display.width", 200, "display.max_columns", 30)
raw = pd.read_csv(RAW)
df = raw.copy()
log = []
def note(issue, column, rows, action):
    log.append({"Issue": issue, "Column": column, "Rows affected": rows, "Action": action})
before_total = raw["Sales"].sum()
print("BEFORE -> rows:", len(raw), "| columns:", raw.shape[1], "| missing cells:", int(raw.isna().sum().sum()))
# %% [markdown]
# ## Step 1 - Missing Postal Code (11 rows)
# All 11 rows belong to **Burlington, Vermont** and no other row has a code for it, so we cannot copy it from the data.
# Burlington, VT main ZIP code is **05401**, so we filled it and recorded this in the log (external knowledge).
# %%
missing = df[df["Postal Code"].isna()]
print(missing[["Row ID", "Order ID", "City", "State", "Postal Code"]].head(5).to_string(index=False))
print("Cities with missing code:", missing[["City", "State"]].drop_duplicates().values.tolist())
mask = df["Postal Code"].isna() & (df["City"] == "Burlington") & (df["State"] == "Vermont")
df.loc[mask, "Postal Code"] = 5401
note("Missing Postal Code", "Postal Code", int(mask.sum()), "Filled with 05401 (Burlington, VT)")
print("Missing after fix:", int(df["Postal Code"].isna().sum()))
# %% [markdown]
# ## Step 2 - Remove duplicate rows
# Two rows (Row ID 3406 and 3407) are identical in every column except Row ID.
# %%
dups = df[df.drop(columns="Row ID").duplicated(keep=False)]
print(dups[["Row ID", "Order ID", "Product ID", "Sales"]].to_string(index=False))
n_before = len(df)
df = df.drop_duplicates(subset=df.columns.drop("Row ID"), keep="first").reset_index(drop=True)
note("Duplicate rows", "all", n_before - len(df), "Removed (kept first)")
print("Rows:", n_before, "->", len(df))
# %% [markdown]
# ## Step 3 - Fix data types
# * Postal Code: decimal number -> 5 character text with leading zeros (ZIP codes are identifiers, not numbers).
# * Order Date / Ship Date: text `dd/mm/yyyy` -> real dates.
# %%
df["Postal Code"] = df["Postal Code"].astype(int).astype(str).str.zfill(5)
note("Postal Code stored as number", "Postal Code", len(df), "Converted to 5-digit text")
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d/%m/%Y")
note("Dates stored as text", "Order Date, Ship Date", len(df) * 2, "Converted to datetime (dd/mm/yyyy parsed)")
print(df[["Order Date", "Ship Date", "Postal Code"]].dtypes.to_string())
# %% [markdown]
# ## Step 4 - Text standardisation and Sales precision
# 251 product names contained hidden non-breaking spaces (\xa0) or double spaces. They look normal on screen but break grouping and matching.
# %%
text_cols = df.select_dtypes(include=["object", "string"]).columns
changed = 0
for c in text_cols:
    new = df[c].str.strip().str.replace(r"\s+", " ", regex=True)
    changed += int((new != df[c]).sum()); df[c] = new
note("Extra spaces in text", "Product Name", changed, "Replaced non-breaking/double spaces with one normal space")
off = int((df["Sales"].round(2) != df["Sales"]).sum())
df["Sales"] = df["Sales"].round(2)
note("Sales with >2 decimals", "Sales", off, "Rounded to 2 decimals")
print("Text cells changed:", changed, "| Sales rounded:", off)
print("(Most of the difference is the removed duplicate order line: 281.37)")
print("Total sales before: {:,.2f} | after: {:,.2f} | difference: {:,.2f}".format(before_total, df["Sales"].sum(), df["Sales"].sum() - before_total))
# %% [markdown]
# ## Step 5 - Validation checks (logic) and things we deliberately kept
# %%
assert df.isna().sum().sum() == 0, "missing values left"
assert not df.drop(columns="Row ID").duplicated().any()
assert (df["Ship Date"] >= df["Order Date"]).all(), "ship before order"
assert (df["Sales"] > 0).all()
assert df["Postal Code"].str.len().eq(5).all()
q1, q3 = df["Sales"].quantile([.25, .75]); fence = q3 + 1.5 * (q3 - q1)
n_out = int((df["Sales"] > fence).sum())
pid = df.groupby("Product ID")["Product Name"].nunique()
print("All validation checks passed")
print("Ship Date >= Order Date: OK | Sales > 0: OK | Postal codes 5 digits: OK")
print(f"Sales outliers (> {fence:,.2f}): {n_out} rows - KEPT (genuine large orders, flagged in the next phase)")
print(f"Product IDs with several names: {int((pid > 1).sum())} - KEPT (we analyse by Product Name / Sub-Category)")
note("Sales outliers (IQR rule)", "Sales", n_out, "Kept - valid big orders; flagged later as 'Is Outlier'")
note("Product ID with several names", "Product ID", int((pid > 1).sum()), "Kept - documented limitation")
# %% [markdown]
# ## BEFORE vs AFTER
# %%
rep = pd.DataFrame({
    "Metric": ["Rows", "Columns", "Missing cells", "Duplicate rows", "Postal Code type", "Order Date type", "Total Sales"],
    "Before": [len(raw), raw.shape[1], int(raw.isna().sum().sum()), int(raw.drop(columns="Row ID").duplicated().sum()),
               str(raw["Postal Code"].dtype), str(raw["Order Date"].dtype), f"{before_total:,.2f}"],
    "After": [len(df), df.shape[1], int(df.isna().sum().sum()), 0, "text (5 digits)", "datetime", f"{df['Sales'].sum():,.2f}"]})
print(rep.to_string(index=False))
rep.to_csv(ROOT / "data" / "processed" / "cleaning_before_after_summary.csv", index=False)
# %%
SHOW = ["Row ID", "Order ID", "Order Date", "City", "State", "Postal Code", "Product ID", "Sales"]
table_png(raw.iloc[[2234, 3405, 3406, 0, 1]][SHOW], "before_cleaning_issues.png", "BEFORE - rows with problems (missing code, duplicate, float code, text dates)", max_rows=5)
# %%
after_view = df.iloc[[2234, 3405, 3406, 0, 1]].copy()
after_view["Order Date"] = after_view["Order Date"].dt.strftime("%Y-%m-%d"); after_view["Ship Date"] = after_view["Ship Date"].dt.strftime("%Y-%m-%d")
table_png(after_view[SHOW], "after_cleaning_same_rows.png", "AFTER - same area of the data (fixed code, duplicate gone, real dates)", max_rows=5)
# %% [markdown]
# ## Save cleaned dataset and cleaning log
# %%
out = df.copy()
out["Order Date"] = out["Order Date"].dt.strftime("%Y-%m-%d"); out["Ship Date"] = out["Ship Date"].dt.strftime("%Y-%m-%d")
out.to_csv(CLEAN, index=False)
pd.DataFrame(log).to_csv(ROOT / "data" / "processed" / "cleaning_log.csv", index=False)
print(pd.DataFrame(log).to_string(index=False))
print("\nSaved:", CLEAN.relative_to(ROOT), "|", len(out), "rows")
