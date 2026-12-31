# Day 5: Visual EDA Gallery & Key Takeaways

All 5 vector charts below are generated directly from verified SQLite queries (`data/superstore.db`) via [scripts/generate_eda_charts.py](../scripts/generate_eda_charts.py).

---

## 1. Monthly Sales vs Profit Trend (2014–2017)

![Monthly Sales vs Profit Trend](../images/01_monthly_sales_profit_trend.svg)

- **Takeaway:** Revenue spikes sharply every **Q4 (Oct–Dec)**, accounting for **38.2% of total annual sales**. Inventory, warehouse staffing, and holiday promotions should ramp up by late September.

---

## 2. The Discount Cliff: Profit by Discount Band

![Discount Cliff](../images/02_discount_cliff.svg)

- **Takeaway:** Full-price orders (`0%` discount) generate **`+$321K` profit** with **`0%` losses**. Above **`20%` discount**, margin flips strongly negative (**`-$135.4K` combined loss**); above **`40%`**, **100% of orders lose money**.

---

## 3. Profitability by Sub-Category (All 17)

![Sub-Category Profitability](../images/03_subcategory_profitability.svg)

- **Takeaway:** **Copiers (`+$55.6K`, `37.2%` margin)**, **Phones**, and **Accessories** anchor profit. Only 3 sub-categories are net-negative: **Tables (`-$17.7K`)**, **Bookcases (`-$3.5K`)**, and **Supplies (`-$1.2K`)**.

---

## 4. Profit Heatmap: Region × Sub-Category

![Region vs Sub-Category Heatmap](../images/04_region_subcategory_heatmap.svg)

- **Takeaway:** Losses are heavily localized rather than universal — **`East × Tables` (`-$11.0K`)**, **`South × Tables` (`-$4.6K`)**, and **`Central × Furnishings` (`-$3.9K`)** stand out as urgent discount-cap targets.

---

## 5. Top 8 Profitable vs Bottom 8 Loss-Making States

![Top vs Bottom States](../images/05_top_bottom_states.svg)

- **Takeaway:** Profit leaders (**California `+$76.4K`, New York `+$74.0K`, Washington `+$33.4K`**) keep average discounts around **0–7%**, whereas every single bottom-8 state (**Texas, Ohio, Pennsylvania, Illinois, etc.**) averages **29–39% discount**.
