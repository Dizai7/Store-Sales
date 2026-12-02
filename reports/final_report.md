# Store Sales Analysis - Final Report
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
* **Q1** Sales grew from $480K (2015) to $722K (2018), +51% in 3 years; 2018 grew 20.3% over 2017.
* **Q2** Strong seasonality: top months are Nov, Dec, Sep; the weakest is Feb. Q4 alone brings 39% of yearly sales.
* **Q3** Technology leads with 36.6% of sales, then Furniture (32.2%) and Office Supplies (31.2%). Top sub-categories: Phones, Chairs, Storage; the weakest is Fasteners.
* **Q4** West is the top region (31.4%) and South the lowest (17.2%). Top states: California, New York, Texas; the top 5 states give 52% of sales.
* **Q5** Top cities: New York City, Los Angeles, Seattle; New York City alone = 11.2% of total sales.
* **Q6** Technology is the top category in every region. Its share ranges from 34% to 39% of each region's sales.
* **Q7** Consumer is the biggest segment (50.8% of sales). Sales per customer are similar across segments (2,807 to 2,917).
* **Q8** The top customer is Sean Miller ($25,043). The top 20% of customers bring 48% of sales, which is less concentrated than the classic 80/20 rule, and no single customer brings more than 1.1% of sales.
* **Q9** Best seller: 'Canon imageCLASS 2200 Advanced Copier' ($61,600). The top 10 products bring 10.8% of sales.
* **Q10** Standard Class is used for 59.8% of order lines. Average shipping time is 4.0 days; it ranges from 0.0 days (Same Day) to 5.0 days (Standard Class).
* **Q11** Average order value is $459 (median $152). The 'Very Large' lines are only 4.7% of lines but bring 43% of sales.
* **Q12** 98% of customers ordered more than once; the average customer placed 6.2 orders in 4 years.

## 5. Dashboard *(Salma Mohamed)*
![dashboard](../images/dashboard_overview.png)

## 6. Recommendations *(Mohamed Reda)*
* Prepare stock and marketing for Sep-Dec, when most sales happen, and plan promotions for the weak months (Jan-Feb).
* Keep growing Technology (largest category) and review the sub-categories with very low sales (Fasteners, Labels, Envelopes).
* The South region has the lowest share of sales: investigate whether it is a demand or a coverage problem.
* Protect the large-order customers: lines above $1,000 are under 5% of lines but about 43% of sales.

## 7. Limitations
The data has only Sales (no profit or cost), so we cannot say which products are profitable. Some Product IDs carry several names. One postal code was filled from outside knowledge.
