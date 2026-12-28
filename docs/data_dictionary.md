# Data Dictionary & Metric Definitions

Detailed schema reference for `data/raw/Sample - Superstore.csv` (`9,994` rows × `21` columns, `latin1` encoding).

---

## 1. Column Schema

| Column Name | Target Type | Unique Values | Empty | Example / Range | Notes |
|---|---|---:|---:|---|---|
| `Row ID` | `INTEGER` | 9,994 | 0 | `1` – `9994` | Unique line-item identifier (primary key candidate) |
| `Order ID` | `TEXT` | 5,009 | 0 | `CA-2014-100006` | One order can contain multiple product rows |
| `Order Date` | `DATE` | 1,237 | 0 | `2014-01-03` to `2017-12-30` | Raw format is `M/D/YYYY` |
| `Ship Date` | `DATE` | 1,334 | 0 | `1/1/2015` – `1/1/2018`+ | Raw format is `M/D/YYYY` |
| `Ship Mode` | `TEXT` | 4 | 0 | `Standard Class`, `Second Class`, `First Class`, `Same Day` | Delivery tier |
| `Customer ID` | `TEXT` | 793 | 0 | `AA-10315` | Consistent 1:1 with `Customer Name` (`793` each) |
| `Customer Name` | `TEXT` | 793 | 0 | `Aaron Bergman` | Customer full name |
| `Segment` | `TEXT` | 3 | 0 | `Consumer`, `Corporate`, `Home Office` | Customer segment |
| `Country` | `TEXT` | 1 | 0 | `United States` | Constant column (single country) |
| `City` | `TEXT` | 531 | 0 | `Aberdeen`, `New York City` | Customer city |
| `State` | `TEXT` | 49 | 0 | `Alabama` – `Wyoming` | 48 states + District of Columbia |
| `Postal Code` | `TEXT` | 631 | 0 | `05408`, `10009` | **Keep as `TEXT`** to preserve leading zeros |
| `Region` | `TEXT` | 4 | 0 | `Central`, `East`, `South`, `West` | Geographic sales region |
| `Product ID` | `TEXT` | 1,862 | 0 | `FUR-BO-10000112` | Notice 1,862 IDs vs 1,850 names (check on Day 2) |
| `Category` | `TEXT` | 3 | 0 | `Furniture`, `Office Supplies`, `Technology` | Top-level product category |
| `Sub-Category` | `TEXT` | 17 | 0 | `Accessories` – `Tables` | Detailed product group (see list below) |
| `Product Name` | `TEXT` | 1,850 | 0 | `#10 Self-Seal White Envelopes` | Product display name |
| `Sales` | `DECIMAL` | 5,825 | 0 | `0.444` to `22,638.48` | Line-item revenue (USD) |
| `Quantity` | `INTEGER` | 14 | 0 | `1` to `14` | Units sold in line item |
| `Discount` | `DECIMAL` | 12 | 0 | `0.0` to `0.8` | Discount fraction (`0.2` = 20% off) |
| `Profit` | `DECIMAL` | 7,287 | 0 | `-6,599.978` to `8,399.976` | Net profit/loss (negative = loss) |

### All 17 Sub-Categories
`Accessories`, `Appliances`, `Art`, `Binders`, `Bookcases`, `Chairs`, `Copiers`, `Envelopes`, `Fasteners`, `Furnishings`, `Labels`, `Machines`, `Paper`, `Phones`, `Storage`, `Supplies`, `Tables`

### Observed Discount Levels (12 distinct values)
`0%`, `10%`, `15%`, `20%`, `30%`, `32%`, `40%`, `45%`, `50%`, `60%`, `70%`, `80%`

---

## 2. Initial Data Quality Notes (To Check on Day 2)

- **Leading zeros in `Postal Code`:** e.g., `05408` — must be read as string (`dtype={"Postal Code": str}`) so zeros aren't dropped.
- **Encoding:** File requires `latin1` when loaded in Python/Pandas.
- **`Product ID` vs `Product Name` mismatch:** `1,862` unique IDs vs `1,850` unique names — verify whether some names map to multiple product IDs.
- **Duplicate check:** Verify whether any duplicate rows exist (ignoring `Row ID`).
- **Date formatting:** Convert `Order Date` and `Ship Date` to ISO `YYYY-MM-DD` for clean SQLite/SQL sorting and Power BI time intelligence.

---

## 3. Core Business KPI Definitions

| Metric | Formula | Business Meaning |
|---|---|---|
| **Total Sales** | `SUM(Sales)` | Gross line-item revenue (USD) |
| **Total Profit** | `SUM(Profit)` | Net profit after costs & discounts (USD) |
| **Profit Margin (%)** | `(SUM(Profit) / SUM(Sales)) * 100` | Profit earned per $100 of sales |
| **Total Orders** | `COUNT(DISTINCT Order ID)` | Unique customer orders placed |
| **Average Order Value (AOV)** | `SUM(Sales) / COUNT(DISTINCT Order ID)` | Average revenue generated per order |
| **Shipping Delay (Days)** | `Ship Date - Order Date` | Fulfillment turnaround time |
| **Repeat Customer Rate (%)** | `(Customers with >= 2 Orders / Total Customers) * 100` | Share of returning buyers |
| **YoY Revenue Growth (%)** | `((Current Year Sales - Prev Year Sales) / Prev Year Sales) * 100` | Annual top-line growth rate |
| **Discount Band** | `0%`, `1–10%`, `11–20%`, `21–40%`, `>40%` | Grouped tiers to analyze margin erosion |
