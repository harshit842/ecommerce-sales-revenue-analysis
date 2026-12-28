# E-Commerce Sales & Revenue Analysis

End-to-end **Data Analytics** portfolio project analyzing retail sales, profitability, discount impact, shipping performance, and regional trends using the **Sample Superstore** dataset.

> **Status:** Day 1 — Project Setup & Problem Framing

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

### Data Dictionary

| Column | Description |
|---|---|
| `Row ID` | Unique row number |
| `Order ID` | Unique order identifier |
| `Order Date` | Date when the order was placed |
| `Ship Date` | Date when the order was shipped |
| `Ship Mode` | Delivery class (`Standard Class`, `Second Class`, `First Class`, `Same Day`) |
| `Customer ID` | Unique customer identifier |
| `Customer Name` | Full name of the customer |
| `Segment` | Customer segment (`Consumer`, `Corporate`, `Home Office`) |
| `Country` | Country of the order (United States) |
| `City` | City of the customer |
| `State` | State of the customer |
| `Postal Code` | Postal/ZIP code |
| `Region` | Geographic region (`East`, `West`, `Central`, `South`) |
| `Product ID` | Unique product identifier |
| `Category` | Main product category (`Furniture`, `Office Supplies`, `Technology`) |
| `Sub-Category` | Product sub-category (e.g., `Phones`, `Chairs`, `Tables`, `Binders`) |
| `Product Name` | Name of the product |
| `Sales` | Revenue generated from the line item (USD) |
| `Quantity` | Number of units sold |
| `Discount` | Discount rate applied (e.g., `0.2` = 20%) |
| `Profit` | Net profit or loss generated (USD) |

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

## Project Structure

```text
ecommerce-sales-revenue-analysis/
├── data/
│   ├── raw/          # Original Sample - Superstore.csv (do not modify)
│   └── cleaned/      # Cleaned dataset ready for SQL & Power BI
├── sql/              # SQL schema & business analysis queries
├── notebooks/        # Python EDA & data cleaning notebooks
├── dashboard/        # Power BI (.pbix) file
├── images/           # Exported dashboard screenshots & EDA charts
├── .gitignore
└── README.md
```

---

## 7-Day Roadmap

- [x] **Day 1:** Project setup, problem statement, data dictionary & 12 business questions
- [ ] **Day 2:** Data inspection & cleaning (types, dates, nulls, duplicates, derived columns)
- [ ] **Day 3:** Load cleaned data into SQL & answer core KPI queries
- [ ] **Day 4:** Advanced SQL analysis (trends, `RANK`, `LAG`, CTEs, Pareto, repeat customers)
- [ ] **Day 5:** Python/Excel deep dive (discount vs profit, loss-making products, charts)
- [ ] **Day 6:** Build interactive Power BI dashboard + export screenshots
- [ ] **Day 7:** Finalize README with visuals, key insights & business recommendations

---

## Key Insights & Recommendations

*(To be updated on Day 7 after completing SQL, EDA, and Dashboard analysis.)*
