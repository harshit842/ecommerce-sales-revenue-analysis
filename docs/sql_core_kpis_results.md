# Day 3: Core SQL KPI Results (Q1–Q4)

Generated automatically by [scripts/run_sql_report.py](../scripts/run_sql_report.py) executing [sql/01_core_kpis.sql](../sql/01_core_kpis.sql) against `data/superstore.db` (`9,993` cleaned rows, `2014–2017`).

## Q1 - Executive Overall KPIs

| line_items | total_orders | total_customers | total_units_sold | total_sales_usd | total_profit_usd | profit_margin_pct | avg_order_value_usd | avg_profit_per_order_usd | avg_shipping_days | loss_line_items | loss_line_item_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 9993 | 5009 | 793 | 37871 | 2,296,919.49 | 286,409.08 | 12.47 | 458.56 | 57.18 | 3.96 | 1870 | 18.71 |

## Q2a - Yearly Performance & YoY Growth

| order_year | orders | active_customers | sales_usd | yoy_sales_growth_pct | profit_usd | yoy_profit_growth_pct | profit_margin_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2014 | 969 | 595 | 483,966.13 | — | 49,556.03 | — | 10.24 |
| 2015 | 1038 | 573 | 470,532.51 | -2.78 | 61,618.60 | 24.34 | 13.10 |
| 2016 | 1315 | 638 | 609,205.60 | 29.47 | 81,795.17 | 32.74 | 13.43 |
| 2017 | 1687 | 693 | 733,215.26 | 20.36 | 93,439.27 | 14.24 | 12.74 |

## Q2b - Quarterly Seasonality (All Years Combined)

| order_quarter | orders | sales_usd | sales_share_pct | profit_usd | profit_margin_pct |
| --- | --- | --- | --- | --- | --- |
| Q1 | 694 | 359,681.58 | 15.66 | 48,023.74 | 13.35 |
| Q2 | 1076 | 445,228.25 | 19.38 | 55,296.60 | 12.42 |
| Q3 | 1367 | 613,932.11 | 26.73 | 72,467.08 | 11.80 |
| Q4 | 1872 | 878,077.56 | 38.23 | 110,621.66 | 12.60 |

## Q2c - Monthly Seasonality (All Years Combined)

| order_month | month_name | orders | sales_usd | profit_usd | profit_margin_pct |
| --- | --- | --- | --- | --- | --- |
| 1 | Jan | 178 | 94,924.84 | 9,134.45 | 9.62 |
| 2 | Feb | 162 | 59,751.25 | 10,294.61 | 17.23 |
| 3 | Mar | 354 | 205,005.49 | 28,594.69 | 13.95 |
| 4 | Apr | 343 | 137,480.76 | 11,599.50 | 8.44 |
| 5 | May | 369 | 155,028.81 | 22,411.31 | 14.46 |
| 6 | Jun | 364 | 152,718.68 | 21,285.80 | 13.94 |
| 7 | Jul | 338 | 147,238.10 | 13,832.66 | 9.39 |
| 8 | Aug | 341 | 159,044.06 | 21,776.94 | 13.69 |
| 9 | Sep | 688 | 307,649.95 | 36,857.48 | 11.98 |
| 10 | Oct | 417 | 200,322.98 | 31,784.04 | 15.87 |
| 11 | Nov | 753 | 352,461.07 | 35,468.43 | 10.06 |
| 12 | Dec | 702 | 325,293.50 | 43,369.19 | 13.33 |

## Q3 - Shipping Mode Performance

| ship_mode | orders | order_share_pct | min_days | avg_days | max_days | sales_usd | profit_usd | profit_margin_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Standard Class | 2994 | 59.77 | 3 | 5.01 | 7 | 1,357,934.37 | 164,100.85 | 12.08 |
| Second Class | 964 | 19.25 | 1 | 3.24 | 5 | 459,193.57 | 57,446.64 | 12.51 |
| First Class | 787 | 15.71 | 1 | 2.18 | 4 | 351,428.42 | 48,969.84 | 13.93 |
| Same Day | 264 | 5.27 | 0 | 0.04 | 1 | 128,363.13 | 15,891.76 | 12.38 |

## Q4a - Category Performance

| category | orders | units_sold | sales_usd | sales_share_pct | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | 1544 | 6939 | 836,154.03 | 36.40 | 145,454.95 | 17.40 | 13.23 |
| Office Supplies | 3742 | 22906 | 719,047.03 | 31.30 | 122,490.80 | 17.04 | 15.73 |
| Furniture | 1764 | 8026 | 741,718.42 | 32.29 | 18,463.33 | 2.49 | 17.39 |

## Q4b - Sub-Category Profitability Breakdown

| category | sub_category | units_sold | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct | loss_row_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | Copiers | 234 | 149,528.03 | 55,617.82 | 37.20 | 16.18 | 0.00 |
| Technology | Phones | 3289 | 330,007.05 | 44,515.73 | 13.49 | 15.46 | 15.30 |
| Technology | Accessories | 2976 | 167,380.32 | 41,936.64 | 25.05 | 7.85 | 11.74 |
| Office Supplies | Paper | 5178 | 78,479.21 | 34,053.57 | 43.39 | 7.49 | 0.00 |
| Office Supplies | Binders | 5974 | 203,412.73 | 30,221.76 | 14.86 | 37.23 | 40.25 |
| Furniture | Chairs | 2354 | 328,167.73 | 26,602.23 | 8.11 | 17.00 | 37.99 |
| Office Supplies | Storage | 3158 | 223,843.61 | 21,278.83 | 9.51 | 7.47 | 19.03 |
| Office Supplies | Appliances | 1729 | 107,532.16 | 18,138.01 | 16.87 | 16.65 | 14.38 |
| Furniture | Furnishings | 3563 | 91,705.16 | 13,059.14 | 14.24 | 13.83 | 17.45 |
| Office Supplies | Envelopes | 906 | 16,476.40 | 6,964.18 | 42.27 | 8.03 | 0.00 |
| Office Supplies | Art | 3000 | 27,118.79 | 6,527.79 | 24.07 | 7.49 | 0.00 |
| Office Supplies | Labels | 1400 | 12,486.31 | 5,546.25 | 44.42 | 6.87 | 0.00 |
| Technology | Machines | 440 | 189,238.63 | 3,384.76 | 1.79 | 30.61 | 38.26 |
| Office Supplies | Fasteners | 914 | 3,024.28 | 949.52 | 31.40 | 8.20 | 5.53 |
| Office Supplies | Supplies | 647 | 46,673.54 | -1,189.10 | -2.55 | 7.68 | 17.37 |
| Furniture | Bookcases | 868 | 114,880.00 | -3,472.56 | -3.02 | 21.11 | 47.81 |
| Furniture | Tables | 1241 | 206,965.53 | -17,725.48 | -8.56 | 26.13 | 63.64 |
