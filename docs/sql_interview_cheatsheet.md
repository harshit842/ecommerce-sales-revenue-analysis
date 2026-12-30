# SQL Interview Cheat-Sheet (Days 3 & 4)

A quick, plain-English guide to every SQL concept and key number in [01_core_kpis.sql](../sql/01_core_kpis.sql) and [02_advanced_analysis.sql](../sql/02_advanced_analysis.sql).

---

## 1. SQL Concepts Demonstrated (and Where)

| Concept | Used In | What It Does |
|---|---|---|
| `CREATE TABLE` + `CHECK` + `INDEX` | `00_schema.sql` | Enforces data integrity (`sales > 0`, `discount` 0–1) and speeds up filtering |
| `COUNT(DISTINCT ...)` | Q1, Q2, Q3, Q8, Q10 | Counts unique orders/customers instead of double-counting line items |
| `CASE WHEN` | Q1, Q2c, Q6, Q10, Q12 | Creates conditional buckets (loss rows, month names, frequency tiers, custom sort order) |
| **CTEs (`WITH ...`)** | Q2a, Q5a/b, Q10, Q11 | Breaks complex multi-step logic into clean, readable virtual tables |
| **`LAG()` Window Function** | Q2a | Compares current year sales/profit against the previous year for YoY growth |
| **`RANK()` / `DENSE_RANK()`** | Q5a, Q5b, Q9 | Ranks top/bottom products and customers cleanly without losing ties |
| **`NTILE(5)`** | Q11 | Splits customers into 5 equal revenue tiers (quintiles) for Pareto check |
| **Running Total (`SUM() OVER`)** | Q11 | Computes cumulative revenue share across customer quintiles |
| **`HAVING`** | Q7b, Q12 | Filters *grouped* results (e.g., states with net loss, `Region × Sub-Category` losing > `$1,000`) |

---

## 2. 60-Second Interview Summary (Exact Numbers)

1. **The Discount Cliff (Q6):**
   - Orders at **`0%` discount** generate **`+$320,988` profit (`29.51%` margin, `0%` loss)**.
   - Orders above **`20%` discount** lose **`-$135,364`** combined — and **`>40%` discount loses money `100%` of the time** (`-77.40%` margin).
2. **State Loss Pattern (Q7b/Q7c):**
   - Worst 4 states (**Texas `-$25.7K`, Ohio `-$17.0K`, Pennsylvania `-$15.6K`, Illinois `-$12.6K`**) all average **32–39% discount**.
   - Top 2 states (**California `+$76.4K`, New York `+$74.0K`**) average only **5–7% discount**.
3. **Top Profit Recovery Target (Q12):**
   - **`East × Tables`** alone loses **`-$11,025`** (`97.50%` of orders lose money at `37.38%` avg discount).
4. **Customer Loyalty & Pareto (Q10/Q11):**
   - **`98.49%`** of customers are repeat buyers (`>= 2` orders).
   - Top **20% of customers (`159` VIPs)** generate **`48.1%` of revenue** (`$1.11M`) and **`59.5%` of total profit** (`$170.5K`).
5. **Data Quality Awareness:**
   - Product rankings group by `product_name` (not `product_id` alone) because Day 2 profiling found `32` `product_id`s mapped to 2 distinct product names.

---

## 3. Common Follow-Up Question

**Q: Why use `COUNT(DISTINCT order_id)` instead of `COUNT(*)` for AOV?**  
> Because the dataset grain is **one row per line item**, not one row per order (`9,993` rows across `5,009` orders). Using `COUNT(*)` would understate AOV by nearly half (`$229.85` instead of the true **`$458.56`**).
