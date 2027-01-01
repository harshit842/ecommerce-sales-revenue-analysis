# E-Commerce Sales & Revenue Analysis

![Status](https://img.shields.io/badge/Status-Day%206%20Complete-brightgreen)
![Data Validation](https://img.shields.io/badge/Data%20Validation-Passing%20(9%2C993%20rows)-brightgreen)
![Python](https://img.shields.io/badge/Python-Pandas%20%7C%20Seaborn-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-SQLite%20%7C%20CTEs%20%7C%20Windows-4479A1?logo=sqlite&logoColor=white)
![Power BI](https://img.shields.io/badge/BI-Power%20BI-F2C811?logo=powerbi&logoColor=black)

End-to-end **Data Analytics** portfolio project analyzing retail sales, profitability, discount impact, shipping performance, and regional trends using the **Sample Superstore** dataset.

> **Quick Links:** [Interactive Dashboard](dashboard/superstore_interactive_dashboard.html) · [Power BI DAX](dashboard/powerbi_dax_measures.dax) · [Visual Gallery](docs/eda_visual_insights.md) · [Core SQL](docs/sql_core_kpis_results.md) · [Advanced SQL](docs/sql_advanced_results.md) · [SQL Cheat-Sheet](docs/sql_interview_cheatsheet.md)

---

## Business Problem Statement

An online/retail superstore generates consistent sales across multiple regions, customer segments, and product categories, yet certain sub-categories and orders produce **negative profit (losses)**. Management needs clear, data-backed answers to:

1. Where is revenue and profit actually coming from?
2. Which products, regions, and discount levels are silently hurting profitability?
3. What concrete actions should the business take to grow revenue **and** profit margin?

---

## Tech Stack

- **Data Cleaning & Quick Checks:** Excel / Python (`Pandas`)
- **Database & Querying:** SQL (`SQLite` / MySQL / PostgreSQL compatible)
- **Exploratory Data Analysis (EDA):** Python (`Pandas`, `Matplotlib`, `Seaborn`)
- **Dashboard & Storytelling:** Power BI Desktop

---

## Dataset Overview

- **Source:** [Kaggle — Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)
- **File:** `data/raw/Sample - Superstore.csv` (~2.3 MB)
- **Size:** **9,994 rows × 21 columns** | **5,009 unique orders** | **793 unique customers**
- **Date Range:** `2014-01-03` to `2017-12-30` (4 years)
- **Note:** Encoding is `latin1` when loading via Python `pandas.read_csv(..., encoding="latin1")`.

### Key Schema Highlights

- **Primary grain:** One row per product line item within an order (`Row ID` unique across all 9,994 rows).
- **Zero missing values** across all 21 columns in the raw file.
- **Data quality flags for Day 2:** `Postal Code` contains leading zeros (store as `TEXT`), and `Product ID` (`1,862`) vs `Product Name` (`1,850`) needs verification.
- See the full column schema, all 17 sub-categories, and KPI formulas in [docs/data_dictionary.md](docs/data_dictionary.md).

---

## 12 Business Questions to Answer

### Core KPIs & Trends
1. What are the overall **Total Sales, Total Profit, Profit Margin (%), Total Orders, Total Customers, and Average Order Value (AOV)**?
2. How have **monthly and yearly Sales & Profit** trended over time (YoY growth & seasonality)?
3. What is the **average shipping delay** (`Ship Date - Order Date`) by `Ship Mode`, and which mode is most used?

### Product & Discount Profitability
4. Which **Categories & Sub-Categories** drive the highest sales vs highest profit?
5. Which **Sub-Categories and Top 10 Products** are generating the biggest **losses**?
6. How does **Discount level** (0%, 1–10%, 11–20%, 21–40%, >40%) impact Profit Margin?

### Regional & Segment Performance
7. Which **Regions and States** are top performers and which states are unprofitable?
8. How do **Sales, Profit, and Order Volume** compare across `Consumer`, `Corporate`, and `Home Office` segments?

### Customer Insights
9. Who are the **Top 10 Customers** by total revenue and total profit?
10. What percentage of customers are **repeat buyers** (placed more than 1 order)?
11. What is the **revenue concentration** (Pareto 80/20 check — % of sales from top 20% products/customers)?
12. Which **loss-making segments/categories** should be targeted first with pricing or discount caps?

---

## Quick Start

```bash
git clone https://github.com/harshit842/ecommerce-sales-revenue-analysis.git
cd ecommerce-sales-revenue-analysis
python scripts/clean_data.py
python scripts/validate_cleaned_data.py
python scripts/load_to_sqlite.py
python scripts/run_sql_report.py
python scripts/generate_eda_charts.py
python scripts/build_dashboard.py
pip install -r requirements.txt
```

## Project Structure

```text
ecommerce-sales-revenue-analysis/
├── data/
│   ├── raw/          # Original Sample - Superstore.csv (do not modify)
│   └── cleaned/      # Cleaned dataset ready for SQL & Power BI
├── docs/             # Data dictionary, cleaning report & 7-day execution plan
├── scripts/          # Reproducible data cleaning script (stdlib Python)
├── sql/              # SQL schema & business analysis queries
├── notebooks/        # Python EDA & data cleaning notebooks
├── dashboard/        # Power BI (.pbix) file
├── images/           # Exported dashboard screenshots & EDA charts
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 7-Day Roadmap

- [x] **Day 1:** Project setup, problem statement, data dictionary & 12 business questions
- [x] **Day 2:** Data inspection & cleaning (`9,993 × 30` clean UTF-8 CSV, 1 dup removed, 438 ZIPs padded, 225 NBSP cells fixed, 9 derived columns) — see [docs/data_cleaning_report.md](docs/data_cleaning_report.md)
- [x] **Day 3:** Load cleaned data into SQLite & answer core KPI queries Q1–Q4 (YoY growth, Q4 seasonality, shipping modes, category/sub-category loss audit) — see [docs/sql_core_kpis_results.md](docs/sql_core_kpis_results.md)
- [x] **Day 4:** Advanced SQL analysis Q5–Q12 (discount cliff, loss-making products, regional/state breakdown, repeat buyers, Pareto quintiles, discount-cap targets) — see [docs/sql_advanced_results.md](docs/sql_advanced_results.md) & [docs/sql_interview_cheatsheet.md](docs/sql_interview_cheatsheet.md)
- [x] **Day 5:** Python EDA & 5 publication-grade SVG charts (monthly trend, discount cliff, sub-category ranking, region heatmap, top/bottom states) — see [docs/eda_visual_insights.md](docs/eda_visual_insights.md)
- [x] **Day 6:** 2-page interactive HTML dashboard (live slicers, KPIs, trend, discount cliff, states, loss products) + Power BI DAX measures & build guide — see [dashboard/superstore_interactive_dashboard.html](dashboard/superstore_interactive_dashboard.html) & [dashboard/powerbi_build_guide.md](dashboard/powerbi_build_guide.md)
- [ ] **Day 7:** Finalize README with visuals, key insights & business recommendations

---

## Key Visuals

![The Discount Cliff: Total Profit by Discount Band](images/02_discount_cliff.svg)

![Profitability by Sub-Category](images/03_subcategory_profitability.svg)

> View all 5 charts (including the 48-month trend, Region × Sub-Category heatmap, and Top/Bottom States) in [docs/eda_visual_insights.md](docs/eda_visual_insights.md).

## Key Insights & Recommendations *(Updated through Day 5)*

- **The Discount Cliff (Biggest Finding):** Orders with `0%` discount earn **`+$321K` profit (`29.5%` margin, `0%` loss)**. Discounts **`>20%`** destroy **`-$135K`** in profit — and **`>40%` discounts lose money `100%` of the time** (`-77.4%` margin).
- **Geography Mirrors Discounting:** **Texas (`-$25.7K`), Ohio (`-$17.0K`), Pennsylvania (`-$15.6K`), and Illinois (`-$12.6K`)** all average `32–39%` discounts, whereas top performers **California (`+$76.4K`)** and **New York (`+$74.0K`)** average only `5–7%`.
- **Furniture Margin Trap:** Furniture brings `32.3%` of sales (`$742K`) but only **`2.49%` profit margin** (`$18.5K` profit). **`East × Tables`** alone loses **`-$11,025`** (`97.5%` loss rows).
- **Top Engine & VIP Pareto:** **Copiers** earns **`$55,618` profit** (`37.2%` margin, `0%` loss); the **top 20% of customers (`159` VIPs)** generate **`48.1%` of revenue** and **`59.5%` of total profit**.
- **Q4 Seasonality:** **Q4 drives `38.2%` of annual revenue** (`$878K` of `$2.30M`), peaking in **Nov (`$352K`)** and **Dec (`$325K`)**.

*(Full dashboard visuals and prioritized executive recommendations will be finalized across Days 5–7.)*
