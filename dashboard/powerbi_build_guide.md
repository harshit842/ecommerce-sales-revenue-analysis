# Power BI Desktop Build Guide (2-Page Report Blueprint)

A step-by-step blueprint to reproduce the interactive report in **Power BI Desktop** using `data/cleaned/superstore_cleaned.csv` and [powerbi_dax_measures.dax](powerbi_dax_measures.dax).

> **Live Preview Available Now:** Open [superstore_interactive_dashboard.html](superstore_interactive_dashboard.html) in any browser (zero install required) to explore the exact same 2-page interactive report with live slicers.

---

## 1. Data Loading & Model Setup

1. Open **Power BI Desktop** → **Get Data → Text/CSV** → select `data/cleaned/superstore_cleaned.csv` (`UTF-8`).
2. In **Power Query**, verify column data types:
   - `Postal Code` → **Text** *(critical — preserves leading zeros like `05408`)*
   - `Order Date`, `Ship Date` → **Date**
   - `Sales`, `Profit`, `Discount`, `Unit Price`, `Profit Margin Pct` → **Decimal Number**
   - `Quantity`, `Shipping Days`, `Order Year`, `Order Month`, `Is Profitable` → **Whole Number**
3. Create the `DimDate` table from [powerbi_dax_measures.dax](powerbi_dax_measures.dax) and mark it as the **Date Table**.
4. Create a **1-to-Many** relationship: `DimDate[Date]` → `superstore_cleaned[Order Date]`.
5. Sort `Discount Band` manually using a custom sort order (`0%`, `1-10%`, `11-20%`, `21-40%`, `>40%`).

---

## 2. Visual Design Palette

- **Primary Navy (Header/Title):** `#0F172A`
- **Revenue / Neutral Accent:** `#2563EB`
- **Positive Profit:** `#10B981`
- **Loss / High Discount Alert:** `#EF4444`
- **Neutral Background:** `#F8FAFC` | **Card Surface:** `#FFFFFF`

---

## 3. Two-Page Wireframe

### Page 1: Executive Overview
- **Top Slicer Bar:** `Year`, `Region`, `Category`, `Segment`
- **KPI Card Row (6 cards):** `[Total Sales]`, `[Total Profit]`, `[Profit Margin %]`, `[Total Orders]`, `[Average Order Value]`, `[Loss Line Item %]`
- **Left (65% width):** Line Chart — Monthly `[Total Sales]` & `[Total Profit]` by `DimDate[Year-Month]`
- **Right (35% width):** Stacked Bar / Donut — `[Total Sales]` & `[Profit Margin %]` by `Category`
- **Bottom Left:** Matrix/Table — `Region` with Sales, Profit, Margin %, Loss %
- **Bottom Right:** Bar/Table — `Ship Mode` with Order Share, Avg Shipping Days, Margin %

### Page 2: Profitability & Discounts
- **Top Slicer Bar:** Synced with Page 1
- **Top Left:** Clustered Column Chart — `[Total Profit]` by `Discount Band` (conditional color: `[Profit Color Flag]`)
- **Top Right:** Horizontal Bar Chart — `[Total Profit]` by `Sub-Category` (sorted descending)
- **Bottom Left:** Filled US Map / Table — `State` Profit with `[Avg Discount %]` conditional badges
- **Bottom Right:** Top-N Table — Bottom 10 Loss-Making `Product Name`s with Loss & Avg Discount %

---

## 4. Verification Checklist (Must Match SQL!)

- `Total Sales`: **`$2,296,919.49`**
- `Total Profit`: **`$286,409.08`** (`12.47%` margin)
- `Total Orders`: **`5,009`** | `Average Order Value`: **`$458.56`**
- `Profit at Zero Discount`: **`+$320,987.60`**
- `Loss at High Discount (>20%)`: **`-$135,364.00`**
