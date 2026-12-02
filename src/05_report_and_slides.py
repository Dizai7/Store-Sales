# Final report (markdown) and presentation (pptx). Prepared by Salma Mohamed El-Sayed Hamed; intro/conclusion by Mohamed Reda.
import sys, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils import *
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

ans = pd.read_csv(ROOT / "data" / "processed" / "analysis_answers.csv").set_index("Question")["Answer"].to_dict()
(ROOT / "reports").mkdir(exist_ok=True)

report = f"""# Store Sales Analysis - Final Report
Team: Mohamed Reda Mohamed Abu Omar (Leader), Elham Ahmed Mohamed, Fatma Emad Mesbah, Salma Mohamed El-Sayed Hamed

## 1. Problem and objective *(Mohamed Reda)*
A retail store wants to know which categories, regions, customer segments and periods drive sales, so decision makers can plan better.
Data: 9,800 order lines, 2015-2018, 18 columns (`data/raw/`).

## 2. Data cleaning *(Elham Ahmed)*
See `data/processed/cleaning_log.csv`. Result: 9,799 rows, 0 missing values, 0 duplicates, correct types.
Main fixes: 11 missing postal codes (Burlington, VT), 1 duplicate row, dates and postal codes converted, 251 product names with hidden spaces, Sales rounded to 2 decimals.

## 3. Added columns *(Fatma Emad)*
12 new columns (time, delivery and order-size groups) took the data from 18 to 30 columns.

## 4. Analysis questions and findings *(Fatma Emad)*
""" + "\n".join(f"* **{k}** {v}" for k, v in ans.items()) + f"""

## 5. Dashboard *(Salma Mohamed)*
![dashboard](../images/dashboard_overview.png)

## 6. Recommendations *(Mohamed Reda)*
* Prepare stock and marketing for Sep-Dec, when most sales happen, and plan promotions for the weak months (Jan-Feb).
* Keep growing Technology (largest category) and review the sub-categories with very low sales (Fasteners, Labels, Envelopes).
* The South region has the lowest share of sales: investigate whether it is a demand or a coverage problem.
* Protect the large-order customers: lines above $1,000 are under 5% of lines but about 43% of sales.

## 7. Limitations
The data has only Sales (no profit or cost), so we cannot say which products are profitable. Some Product IDs carry several names. One postal code was filled from outside knowledge.
"""
(ROOT / "reports" / "final_report.md").write_text(report, encoding="utf-8")

prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.33), Inches(7.5)
def slide(title, by=None, bullets=None, image=None, img_w=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    tb = s.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12), Inches(0.9)); p = tb.text_frame.paragraphs[0]
    p.text = title; p.font.size = Pt(30); p.font.bold = True; p.font.color.rgb = RGBColor(0x19, 0x19, 0x19)
    if by:
        t2 = s.shapes.add_textbox(Inches(0.6), Inches(1.05), Inches(12), Inches(0.4)); q = t2.text_frame.paragraphs[0]
        q.text = "Presented by: " + by; q.font.size = Pt(14); q.font.color.rgb = RGBColor(0x25, 0x7d, 0xe0)
    if bullets:
        t3 = s.shapes.add_textbox(Inches(0.6), Inches(1.7), Inches(6.2 if image else 12), Inches(5)); tf = t3.text_frame; tf.word_wrap = True
        for i, b in enumerate(bullets):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.text = "- " + b; para.font.size = Pt(18); para.space_after = Pt(10)
    if image:
        if bullets: s.shapes.add_picture(str(IMG / image), Inches(7), Inches(1.7), width=Inches(img_w or 6))
        else: s.shapes.add_picture(str(IMG / image), Inches((13.33 - (img_w or 12)) / 2), Inches(1.5), width=Inches(img_w or 12))
    return s

slide("Store Sales Dataset Analysis", "Mohamed Reda Mohamed Abu Omar (Leader)", ["DEPI - Rowad Masr Al-Raqmeya | Data Analyst track", "Team: Mohamed Reda, Elham Ahmed, Fatma Emad, Salma Mohamed", "Data: 9,800 order lines | 2015-2018 | USA"])
slide("Problem and plan", "Mohamed Reda", ["Question: what drives the store's sales and where can it grow?", "Week 1: clean data | Week 2: analysis questions", "Week 3: dashboard | Week 4: report and presentation", "Work split: cleaning (Elham), added columns + analysis (Fatma), dashboard + report (Salma), planning + GitHub (Mohamed)"])
slide("Data cleaning - the problems", "Elham Ahmed Mohamed", ["11 missing postal codes (all Burlington, Vermont)", "1 duplicate order line", "Postal codes stored as decimals, dates stored as text", "251 product names with hidden spaces; Sales with 4 decimals"], "before_cleaning_issues.png", 6)
slide("Data cleaning - the result", "Elham Ahmed Mohamed", ["9,800 -> 9,799 rows | 11 -> 0 missing cells | 1 -> 0 duplicates", "Postal code: 5-digit text | Dates: real dates", "Outliers kept and flagged; Product ID quirk documented"], "after_cleaning_same_rows.png", 6)
slide("Added columns", "Fatma Emad Mesbah", ["18 -> 30 columns (12 new)", "Time: year, quarter, month, weekday", "Delivery: shipping days, delivery speed", "Order size: order total, items, sales tier, outlier flag"], "after_enrichment.png", 6)
slide("Analysis - time and products", "Fatma Emad Mesbah", [ans["Q1"], ans["Q2"], ans["Q3"]], "q03_sales_by_subcategory.png", 5)
slide("Analysis - places and customers", "Fatma Emad Mesbah", [ans["Q4"], ans["Q7"], ans["Q8"], ans["Q11"]], "q04_region_state.png", 6)
slide("Dashboard", "Salma Mohamed El-Sayed Hamed", None, "dashboard_overview.png", 8.6)
slide("Conclusions and recommendations", "Mohamed Reda", ["Sales grow every year and peak in Q4: plan stock and promotions around Sep-Dec", "Technology leads; Fasteners, Labels, Envelopes are very small", "South is the weakest region: investigate", "Limitation: no profit data, so profitability is unknown"])
prs.save(ROOT / "reports" / "Store_Sales_Presentation.pptx"); print("saved report + pptx")
