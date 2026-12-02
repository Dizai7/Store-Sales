# %% [markdown]
# # 03 - Analysis Questions and Answers
# **Prepared by:** Fatma Emad Mesbah
#
# Week 2 deliverable: the set of questions the store's decision makers would ask, each answered from the data.
# Every number below is computed from `superstore_enriched.csv`.
# %%
import sys, pandas as pd, numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
pd.set_option("display.width", 200, "display.max_columns", 40)
df = pd.read_csv(ENRICHED, parse_dates=["Order Date", "Ship Date"], dtype={"Postal Code": str})
total = df["Sales"].sum()
print(f"Rows: {len(df):,} | Orders: {df['Order ID'].nunique():,} | Customers: {df['Customer ID'].nunique():,} | Total sales: ${total:,.0f}")
answers = []
def ans(q, text): answers.append((q, text)); print("ANSWER:", text)
# %% [markdown]
# ## Q1. How have sales changed from year to year?
# %%
y = df.groupby("Order Year")["Sales"].sum()
g = y.pct_change() * 100
print(pd.DataFrame({"Sales": y.round(0), "YoY %": g.round(1)}).to_string())
fig, ax = plt.subplots(figsize=(6, 3.4)); ax.bar(y.index.astype(str), y.values, color=BLUE, width=0.55)
for i, v in enumerate(y.values): ax.text(i, v * 1.01, f"${v/1e3:,.0f}K", ha="center", fontsize=9)
ax.set_title("Q1 - Sales by year"); ax.grid(axis="x", visible=False); plt.savefig(IMG / "q01_sales_by_year.png", dpi=150, bbox_inches="tight")
ans("Q1", f"Sales grew from ${y.iloc[0]/1e3:,.0f}K (2015) to ${y.iloc[-1]/1e3:,.0f}K (2018), +{(y.iloc[-1]/y.iloc[0]-1)*100:.0f}% in 3 years; 2018 grew {g.iloc[-1]:.1f}% over 2017.")
# %% [markdown]
# ## Q2. Is there a seasonal pattern across the months?
# %%
m = df.groupby("Order Month")["Sales"].sum()
names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
fig, ax = plt.subplots(figsize=(7, 3.4)); ax.plot(names, m.values, color=BLUE, lw=2, marker="o", ms=5)
ax.set_title("Q2 - Sales by month (all years)"); plt.savefig(IMG / "q02_sales_by_month.png", dpi=150, bbox_inches="tight")
top3 = m.nlargest(3).index.map(lambda i: names[i-1]).tolist(); low = names[m.idxmin()-1]
q4 = df[df["Order Quarter"] == "Q4"]["Sales"].sum() / total * 100
print(m.round(0).to_string())
ans("Q2", f"Strong seasonality: top months are {', '.join(top3)}; the weakest is {low}. Q4 alone brings {q4:.0f}% of yearly sales.")
# %% [markdown]
# ## Q3. Which product category brings the most sales, and which sub-categories?
# %%
c = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
sc = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)
print((c / total * 100).round(1).to_string()); print(); print(sc.round(0).to_string())
fig, ax = plt.subplots(figsize=(7, 5)); bar_h(ax, sc.index, sc.values); ax.set_title("Q3 - Sales by sub-category")
plt.savefig(IMG / "q03_sales_by_subcategory.png", dpi=150, bbox_inches="tight")
ans("Q3", f"{c.index[0]} leads with {c.iloc[0]/total*100:.1f}% of sales, then {c.index[1]} ({c.iloc[1]/total*100:.1f}%) and {c.index[2]} ({c.iloc[2]/total*100:.1f}%). Top sub-categories: {', '.join(sc.index[:3])}; the weakest is {sc.index[-1]}.")
# %% [markdown]
# ## Q4. Which regions and states perform best?
# %%
r = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
st = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
print((r / total * 100).round(1).to_string()); print(); print(st.head(10).round(0).to_string())
fig, axs = plt.subplots(1, 2, figsize=(11, 3.8)); bar_h(axs[0], r.index, r.values); axs[0].set_title("Q4 - Sales by region")
bar_h(axs[1], st.index[:10], st.values[:10]); axs[1].set_title("Top 10 states")
plt.savefig(IMG / "q04_region_state.png", dpi=150, bbox_inches="tight")
top5 = st.head(5).sum() / total * 100
ans("Q4", f"{r.index[0]} is the top region ({r.iloc[0]/total*100:.1f}%) and {r.index[-1]} the lowest ({r.iloc[-1]/total*100:.1f}%). Top states: {', '.join(st.index[:3])}; the top 5 states give {top5:.0f}% of sales.")
# %% [markdown]
# ## Q5. Which cities sell the most?
# %%
ci = df.groupby("City")["Sales"].sum().sort_values(ascending=False).head(10)
print(ci.round(0).to_string())
ans("Q5", f"Top cities: {', '.join(ci.index[:3])}; {ci.index[0]} alone = {ci.iloc[0]/total*100:.1f}% of total sales.")
# %% [markdown]
# ## Q6. How do categories perform inside each region?
# %%
pv = df.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum")
print(pv.round(0).to_string())
share = pv.div(pv.sum(axis=1), axis=0) * 100
print(); print(share.round(1).to_string())
fig, ax = plt.subplots(figsize=(6.5, 3.4)); pv.plot.bar(ax=ax, color=[BLUE, ORANGE, AQUA], width=0.75, rot=0); ax.set_title("Q6 - Category sales by region")
ax.legend(frameon=False); ax.grid(axis="x", visible=False); plt.savefig(IMG / "q06_region_category.png", dpi=150, bbox_inches="tight")
lead = pv.idxmax(axis=1)
ans("Q6", (f"{lead.iloc[0]} is the top category in every region." if lead.nunique() == 1 else f"Top category differs by region: {lead.to_dict()}.") + f" Its share ranges from {share.max(axis=1).min():.0f}% to {share.max(axis=1).max():.0f}% of each region's sales.")
# %% [markdown]
# ## Q7. Which customer segment buys the most?
# %%
sg = df.groupby("Segment").agg(Sales=("Sales", "sum"), Customers=("Customer ID", "nunique"), Orders=("Order ID", "nunique"))
sg["Share %"] = (sg["Sales"] / total * 100).round(1); sg["Sales per customer"] = (sg["Sales"] / sg["Customers"]).round(0)
sg = sg.sort_values("Sales", ascending=False); print(sg.round(1).to_string())
ans("Q7", f"{sg.index[0]} is the biggest segment ({sg['Share %'].iloc[0]}% of sales). Sales per customer are similar across segments ({sg['Sales per customer'].min():,.0f} to {sg['Sales per customer'].max():,.0f}).")
# %% [markdown]
# ## Q8. Who are the top customers and how concentrated is the business?
# %%
cu = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False)
top10 = cu.head(10); print(top10.round(0).to_string())
cum = cu.cumsum() / total; n20 = int(np.ceil(len(cu) * 0.2)); share20 = cum.iloc[n20 - 1] * 100
print(f"\nTop 20% of customers ({n20}) bring {share20:.1f}% of sales")
ans("Q8", f"The top customer is {cu.index[0]} (${cu.iloc[0]:,.0f}). The top 20% of customers bring {share20:.0f}% of sales, which is less concentrated than the classic 80/20 rule, and no single customer brings more than {cu.iloc[0]/total*100:.1f}% of sales.")
# %% [markdown]
# ## Q9. Which products are best sellers?
# %%
pr = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
print(pr.round(0).to_string())
ans("Q9", f"Best seller: '{pr.index[0]}' (${pr.iloc[0]:,.0f}). The top 10 products bring {pr.sum()/total*100:.1f}% of sales.")
# %% [markdown]
# ## Q10. Which shipping mode is used most and how fast is delivery?
# %%
sm = df.groupby("Ship Mode").agg(Lines=("Sales", "size"), Sales=("Sales", "sum"), AvgDays=("Shipping Days", "mean")).sort_values("Lines", ascending=False)
sm["Lines %"] = (sm["Lines"] / len(df) * 100).round(1); print(sm.round(2).to_string())
fig, ax = plt.subplots(figsize=(6, 3.2)); sm["AvgDays"].sort_values().plot.barh(ax=ax, color=BLUE, width=0.55)
ax.set_title("Q10 - Average shipping days by mode"); ax.grid(axis="y", visible=False); plt.savefig(IMG / "q10_ship_mode.png", dpi=150, bbox_inches="tight")
ans("Q10", f"{sm.index[0]} is used for {sm['Lines %'].iloc[0]}% of order lines. Average shipping time is {df['Shipping Days'].mean():.1f} days; it ranges from {sm['AvgDays'].min():.1f} days ({sm['AvgDays'].idxmin()}) to {sm['AvgDays'].max():.1f} days ({sm['AvgDays'].idxmax()}).")
# %% [markdown]
# ## Q11. What is the average order value and how big are orders?
# %%
o = df.drop_duplicates("Order ID")
print(f"Orders: {len(o):,} | Average order value: ${o['Order Sales'].mean():,.2f} | Median: ${o['Order Sales'].median():,.2f}")
print(f"Average lines per order: {o['Items In Order'].mean():.2f}")
t = df.groupby("Sales Tier", observed=True)["Sales"].agg(["size", "sum"]); t["Sales %"] = (t["sum"] / total * 100).round(1); print(t.round(0).to_string())
big = t.loc["Very Large (1000+)", "Sales %"]; bigp = t.loc["Very Large (1000+)", "size"] / len(df) * 100
ans("Q11", f"Average order value is ${o['Order Sales'].mean():,.0f} (median ${o['Order Sales'].median():,.0f}). The 'Very Large' lines are only {bigp:.1f}% of lines but bring {big:.0f}% of sales.")
# %% [markdown]
# ## Q12. Do customers come back? (repeat purchase)
# %%
oc = df.groupby("Customer ID")["Order ID"].nunique()
print(oc.describe().round(2).to_string())
rep = (oc > 1).mean() * 100
ans("Q12", f"{rep:.0f}% of customers ordered more than once; the average customer placed {oc.mean():.1f} orders in 4 years.")
# %% [markdown]
# ## Summary of answers
# %%
summary = pd.DataFrame(answers, columns=["Question", "Answer"])
questions = {"Q1": "How have sales changed from year to year?", "Q2": "Is there a seasonal pattern across months?", "Q3": "Which category / sub-category sells most?",
    "Q4": "Which regions and states perform best?", "Q5": "Which cities sell the most?", "Q6": "How do categories perform inside each region?",
    "Q7": "Which customer segment buys the most?", "Q8": "Who are the top customers / how concentrated are sales?", "Q9": "Which products are best sellers?",
    "Q10": "Which shipping mode is used most and how fast is delivery?", "Q11": "What is the average order value / order size mix?", "Q12": "Do customers come back?"}
summary.insert(1, "Business question", summary["Question"].map(questions))
summary.to_csv(ROOT / "data" / "processed" / "analysis_answers.csv", index=False)
with open(ROOT / "docs" / "analysis_questions_and_answers.md", "w", encoding="utf-8") as f:
    f.write("# Analysis Questions and Answers\n\n*Prepared by Fatma Emad Mesbah - numbers computed by `src/03_analysis_questions.py`.*\n\n")
    for _, row in summary.iterrows(): f.write(f"**{row['Question']}. {row['Business question']}**  \n{row['Answer']}\n\n")
for _, row in summary.iterrows(): print(row["Question"], "-", row["Answer"])
