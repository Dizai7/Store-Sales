# %% [markdown]
# # 04 - Dashboard (KPIs + visuals)
# **Prepared by:** Salma Mohamed El-Sayed Hamed
#
# Week 3 deliverable. The official tool is Power BI: the measures are in `powerbi/DAX_measures.dax` and the page layout
# in `powerbi/dashboard_guide.md`. This notebook builds the same dashboard in Python (PNG + HTML) as a ready preview.
# %%
import sys, base64, pandas as pd, numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
df = pd.read_csv(ENRICHED, parse_dates=["Order Date", "Ship Date"], dtype={"Postal Code": str})
orders = df.drop_duplicates("Order ID")
y = df.groupby("Order Year")["Sales"].sum()
kpi = {"Total Sales": f"${df['Sales'].sum()/1e6:,.2f}M", "Orders": f"{df['Order ID'].nunique():,}", "Customers": f"{df['Customer ID'].nunique():,}",
       "Avg Order Value": f"${orders['Order Sales'].mean():,.0f}", "Avg Shipping Days": f"{df['Shipping Days'].mean():.1f}",
       "Sales Growth 2018": f"+{(y.iloc[-1]/y.iloc[-2]-1)*100:.1f}%"}
print(kpi)
# %% [markdown]
# ## Dashboard page
# %%
fig = plt.figure(figsize=(16, 11), facecolor="white")
gs = fig.add_gridspec(4, 6, height_ratios=[0.55, 1.5, 1.5, 1.5], hspace=0.55, wspace=0.7)
for i, (k, v) in enumerate(kpi.items()):
    ax = fig.add_subplot(gs[0, i]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, fc="#eef4fc", ec="none"))
    ax.text(0.5, 0.6, v, ha="center", va="center", fontsize=19, fontweight="bold", color=INK, transform=ax.transAxes)
    ax.text(0.5, 0.2, k, ha="center", va="center", fontsize=9, color=MUTED, transform=ax.transAxes)
ax = fig.add_subplot(gs[1, 0:3]); ym = df.groupby("Year-Month")["Sales"].sum()
ax.plot(range(len(ym)), ym.values, color=BLUE, lw=2); ax.set_xticks(range(0, len(ym), 6)); ax.set_xticklabels(ym.index[::6], rotation=0, fontsize=8)
ax.set_title("Monthly sales trend"); ax.yaxis.set_major_formatter(lambda v, _: f"${v/1e3:.0f}K")
ax = fig.add_subplot(gs[1, 3:6]); c = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
bar_h(ax, c.index, c.values); ax.set_title("Sales by category")
ax = fig.add_subplot(gs[2, 0:2]); r = df.groupby("Region")["Sales"].sum().sort_values(ascending=False); bar_h(ax, r.index, r.values); ax.set_title("Sales by region")
ax = fig.add_subplot(gs[2, 2:4]); st = df.groupby("State")["Sales"].sum().nlargest(8); bar_h(ax, st.index, st.values); ax.set_title("Top 8 states")
ax = fig.add_subplot(gs[2, 4:6]); sg = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False); bar_h(ax, sg.index, sg.values); ax.set_title("Sales by segment")
ax = fig.add_subplot(gs[3, 0:3]); sc = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False); ax.bar(sc.index, sc.values, color=BLUE, width=0.65)
ax.tick_params(axis="x", rotation=60, labelsize=8); ax.set_title("Sales by sub-category"); ax.grid(axis="x", visible=False); ax.yaxis.set_major_formatter(lambda v, _: f"${v/1e3:.0f}K")
ax = fig.add_subplot(gs[3, 3:5]); sm = df.groupby("Ship Mode")["Shipping Days"].mean().sort_values(); bar_h(ax, sm.index, sm.values, fmt="{:.1f} d"); ax.set_title("Avg shipping days")
ax = fig.add_subplot(gs[3, 5]); q = df.groupby("Order Quarter")["Sales"].sum(); ax.bar(q.index, q.values, color=BLUE, width=0.6); ax.set_title("By quarter"); ax.grid(axis="x", visible=False)
ax.yaxis.set_major_formatter(lambda v, _: f"${v/1e3:.0f}K")
fig.suptitle("Store Sales Dashboard  |  2015-2018", x=0.07, ha="left", fontsize=17, fontweight="bold", color=INK, y=0.97)
fig.savefig(IMG / "dashboard_overview.png", dpi=130, bbox_inches="tight")
# %% [markdown]
# ## Export an HTML version of the dashboard
# %%
b64 = base64.b64encode((IMG / "dashboard_overview.png").read_bytes()).decode()
cards = "".join(f'<div class="k"><b>{v}</b><span>{k}</span></div>' for k, v in kpi.items())
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Store Sales Dashboard</title><style>body{{font-family:system-ui,Arial;margin:0;padding:24px;background:#fff;color:#191919}}
h1{{font-size:22px}}.row{{display:flex;flex-wrap:wrap;gap:12px;margin:16px 0}}.k{{background:#eef4fc;padding:14px 18px;border-radius:8px;min-width:130px}}
.k b{{display:block;font-size:24px}}.k span{{color:#666;font-size:13px}}img{{max-width:100%;height:auto}}p{{color:#666}}</style></head><body>
<h1>Store Sales Dashboard (2015-2018)</h1><p>Prepared by Salma Mohamed El-Sayed Hamed. Preview of the Power BI dashboard.</p><div class="row">{cards}</div>
<img alt="Dashboard charts" src="data:image/png;base64,{b64}"></body></html>"""
(ROOT / "dashboard" / "store_sales_dashboard.html").write_text(html, encoding="utf-8")
print("Saved dashboard/store_sales_dashboard.html")
