# Day 2: Data Quality & Cleaning Report

Cleaning pipeline executed via [scripts/clean_data.py](../scripts/clean_data.py) on `data/raw/Sample - Superstore.csv` → output written to `data/cleaned/superstore_cleaned.csv` (`UTF-8`).

---

## 1. Before vs After Summary

| Check | Raw Dataset | Cleaned Dataset |
|---|---:|---:|
| Rows | 9,994 | **9,993** |
| Columns | 21 | **30** *(+9 derived)* |
| Encoding | `cp1252` (Windows) | **`UTF-8`** |
| Date Format | `M/D/YYYY` | **`YYYY-MM-DD` (ISO)** |
| Exact Duplicate Rows (excl. `Row ID`) | 1 pair (`2` rows) | **0** |
| 4-Digit `Postal Code` (missing leading `0`) | 438 rows | **0** |
| Leading / Trailing Whitespace Cells | 16 cells | **0** |
| Non-Breaking Spaces (`\xa0`) | 225 cells | **0** |
| Negative `Shipping Days` | 0 | **0** |

---

## 2. Issues Found & Fixes Applied

1. **Encoding (`cp1252` → `UTF-8`):** Product names contained Windows-1252 smart quotes (`\x93`, `\x94`). Loaded with `encoding="cp1252"` and exported cleanly as `UTF-8`.
2. **Hidden Non-Breaking Spaces (`\u00a0`):** Cleaned **225 cells** containing non-breaking spaces that can silently break SQL joins, `GROUP BY`, and Power BI slicers.
3. **Outer Whitespace:** Stripped leading/trailing whitespace across **16 cells**.
4. **Truncated `Postal Code`:** Zero-padded **438 rows** (e.g., `5408` → `05408`) so ZIP codes stay valid 5-character strings.
5. **Exact Duplicate Line Item:** Removed 1 duplicate row (`Order ID: US-2014-150119`, `Product ID: FUR-CH-10002965`, `Sales: $281.372`, `Profit: -$12.0588`, `Row ID: 3406` & `3407`).
6. **`Product ID` vs `Product Name` Anomaly (Documented, Not Merged):**
   - **32 `Product ID`s** map to **2 distinct `Product Name`s** (e.g., `FUR-FU-10004848` maps to both a wall clock and solid wood frames).
   - **16 `Product Name`s** map to **>1 `Product ID`**.
   - **Analytical Rule:** Never aggregate product rankings by `Product ID` alone — use `Product Name` (and inspect manually for edge cases).

---

## 3. Engineered Columns Added (+9)

| Column | Logic | Purpose |
|---|---|---|
| `Order Year` | `YEAR(Order Date)` | YoY trend analysis |
| `Order Quarter` | `Q1`–`Q4` | Quarterly seasonality |
| `Order Month` | `1`–`12` | Monthly seasonality |
| `Order YearMonth` | `YYYY-MM` | Continuous time-series sorting |
| `Shipping Days` | `Ship Date - Order Date` | Delivery turnaround KPI (`0`–`7` days) |
| `Unit Price` | `ROUND(Sales / Quantity, 2)` | Effective revenue per unit after discount |
| `Profit Margin Pct` | `ROUND((Profit / Sales) * 100, 2)` | Line-item profitability % |
| `Discount Band` | `0% (No Discount)`, `1-10%`, `11-20%`, `21-40%`, `>40%` | Discount vs margin erosion analysis |
| `Is Profitable` | `1` if `Profit > 0`, else `0` | Quick profitability rate flag |

---

## 4. Verified Post-Cleaning Baseline KPIs

- **Unique Orders:** `5,009`
- **Unique Customers:** `793`
- **Total Sales:** `$2,296,919.49`
- **Total Profit:** `$286,409.08`
- **Overall Profit Margin:** `12.47%`
- **Loss-Making Line Items:** `1,870` (`18.71%` of all rows)
- **Average Shipping Delay:** `3.96 days`

---

## 5. Automated Quality Validation

Run `python scripts/validate_cleaned_data.py` to verify:
- Exact shape (`9,993 × 30`)
- Zero nulls, zero leading/trailing whitespace, zero NBSP characters
- Zero duplicate business rows
- Valid 5-digit `Postal Code`, ISO `YYYY-MM-DD` dates, `Shipping Days` in `[0, 30]`, `Discount` in `[0, 1]`, positive `Sales` & `Quantity`
- Financial reconciliation against raw CSV (excluding removed duplicate `Row ID 3407`): **`diff = $0.0000`** on both Sales and Profit

### Local Verification Result
- **Sales reconciled:** `$2,296,919.49` (`diff: $0.0000`)
- **Profit reconciled:** `$286,409.08` (`diff: $0.0000`)
- **All checks:** PASSED
