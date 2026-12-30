# Day 4: Advanced SQL Analysis Results (Q5–Q12)

Generated automatically by [scripts/run_sql_report.py](../scripts/run_sql_report.py) executing [sql/02_advanced_analysis.sql](../sql/02_advanced_analysis.sql) against `data/superstore.db` (`9,993` cleaned rows, `2014–2017`).

## Q5a - Top 10 Most Profitable Products

| profit_rank | product_name | sub_category | units_sold | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Canon imageCLASS 2200 Advanced Copier | Copiers | 20 | 61,599.82 | 25,199.93 | 40.91 | 12.00 |
| 2 | Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind | Binders | 31 | 27,453.38 | 7,753.04 | 28.24 | 24.00 |
| 3 | Hewlett Packard LaserJet 3310 Copier | Copiers | 38 | 18,839.69 | 6,983.88 | 37.07 | 20.00 |
| 4 | Canon PC1060 Personal Laser Copier | Copiers | 19 | 11,619.83 | 4,570.93 | 39.34 | 15.00 |
| 5 | HP Designjet T520 Inkjet Large Format Printer - 24" Color | Machines | 12 | 18,374.90 | 4,094.98 | 22.29 | 16.67 |
| 6 | Ativa V4110MDD Micro-Cut Shredder | Machines | 11 | 7,699.89 | 3,772.95 | 49.00 | 0.00 |
| 7 | 3D Systems Cube Printer, 2nd Generation, Magenta | Machines | 11 | 14,299.89 | 3,717.97 | 26.00 | 0.00 |
| 8 | Plantronics Savi W720 Multi-Device Wireless Headset System | Accessories | 24 | 9,367.29 | 3,696.28 | 39.46 | 5.71 |
| 9 | Ibico EPK-21 Electric Binding System | Binders | 13 | 15,875.92 | 3,345.28 | 21.07 | 33.33 |
| 10 | Zebra ZM400 Thermal Label Printer | Machines | 6 | 6,965.70 | 3,343.54 | 48.00 | 0.00 |

## Q5b - Top 10 Biggest Loss-Making Products

| loss_rank | product_name | sub_category | units_sold | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Cubify CubeX 3D Printer Double Head Print | Machines | 9 | 11,099.96 | -8,879.97 | -80.00 | 53.33 |
| 2 | Lexmark MX611dhe Monochrome Laser Printer | Machines | 18 | 16,829.90 | -4,589.97 | -27.27 | 40.00 |
| 3 | Cubify CubeX 3D Printer Triple Head Print | Machines | 4 | 7,999.98 | -3,839.99 | -48.00 | 50.00 |
| 4 | Chromcraft Bull-Nose Wood Oval Conference Tables & Bases | Tables | 27 | 9,917.64 | -2,876.12 | -29.00 | 28.00 |
| 5 | Bush Advantage Collection Racetrack Conference Table | Tables | 33 | 9,544.73 | -1,934.40 | -20.27 | 35.00 |
| 6 | GBC DocuBind P400 Electric Binding System | Binders | 27 | 17,965.07 | -1,878.17 | -10.45 | 45.00 |
| 7 | Cisco TelePresence System EX90 Videoconferencing Unit | Machines | 6 | 22,638.48 | -1,811.08 | -8.00 | 50.00 |
| 8 | Martin Yale Chadless Opener Electric Letter Opener | Supplies | 22 | 16,656.20 | -1,299.18 | -7.80 | 10.00 |
| 9 | Balt Solid Wood Round Tables | Tables | 19 | 6,518.75 | -1,201.06 | -18.42 | 20.00 |
| 10 | BoxOffice By Design Rectangular and Half-Moon Meeting Room Tables | Tables | 15 | 1,706.25 | -1,148.44 | -67.31 | 48.33 |

## Q6 - Discount Band vs Profit Margin & Loss Rate

| discount_band | line_items | row_share_pct | sales_usd | profit_usd | profit_margin_pct | loss_row_pct |
| --- | --- | --- | --- | --- | --- | --- |
| 0% (No Discount) | 4798 | 48.01 | 1,087,908.47 | 320,987.60 | 29.51 | 0.00 |
| 1-10% | 94 | 0.94 | 54,369.35 | 9,029.18 | 16.61 | 4.26 |
| 11-20% | 3709 | 37.12 | 792,152.89 | 91,756.30 | 11.58 | 13.99 |
| 21-40% | 459 | 4.59 | 233,856.53 | -35,805.41 | -15.31 | 90.20 |
| >40% | 933 | 9.34 | 128,632.25 | -99,558.59 | -77.40 | 100.00 |

## Q7a - Region Performance

| region | orders | states_count | sales_usd | sales_share_pct | profit_usd | profit_margin_pct | avg_discount_pct | loss_row_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| West | 1611 | 11 | 725,457.82 | 31.58 | 108,418.45 | 14.94 | 10.93 | 9.93 |
| East | 1401 | 14 | 678,499.87 | 29.54 | 91,534.84 | 13.49 | 14.53 | 19.39 |
| South | 822 | 11 | 391,721.91 | 17.05 | 46,749.43 | 11.93 | 14.73 | 15.99 |
| Central | 1175 | 13 | 501,239.89 | 21.82 | 39,706.36 | 7.92 | 24.04 | 31.90 |

## Q7b - Bottom 10 States (Biggest Losses)

| state | region | orders | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- |
| Texas | Central | 487 | 170,188.05 | -25,729.36 | -15.12 | 37.02 |
| Ohio | East | 236 | 77,976.76 | -16,959.32 | -21.75 | 32.50 |
| Pennsylvania | East | 288 | 116,511.91 | -15,559.96 | -13.35 | 32.86 |
| Illinois | Central | 276 | 80,166.10 | -12,607.89 | -15.73 | 39.00 |
| North Carolina | South | 136 | 55,603.16 | -7,490.91 | -13.47 | 28.35 |
| Colorado | West | 79 | 32,108.12 | -6,527.86 | -20.33 | 31.65 |
| Tennessee | South | 91 | 30,661.87 | -5,341.69 | -17.42 | 29.13 |
| Arizona | West | 108 | 35,282.00 | -3,427.92 | -9.72 | 30.36 |
| Florida | South | 200 | 89,473.71 | -3,399.30 | -3.80 | 29.93 |
| Oregon | West | 56 | 17,431.15 | -1,190.47 | -6.83 | 28.87 |

## Q7c - Top 10 States by Profit

| state | region | orders | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- |
| California | West | 1021 | 457,687.63 | 76,381.39 | 16.69 | 7.28 |
| New York | East | 562 | 310,876.27 | 74,038.55 | 23.82 | 5.53 |
| Washington | West | 256 | 138,641.27 | 33,402.65 | 24.09 | 6.40 |
| Michigan | Central | 117 | 76,269.61 | 24,463.19 | 32.07 | 0.71 |
| Virginia | South | 115 | 70,636.72 | 18,597.95 | 26.33 | 0.00 |
| Indiana | Central | 73 | 53,555.36 | 18,382.94 | 34.33 | 0.00 |
| Georgia | South | 91 | 49,095.84 | 16,250.04 | 33.10 | 0.00 |
| Kentucky | South | 61 | 36,591.75 | 11,199.70 | 30.61 | 0.00 |
| Minnesota | Central | 44 | 29,863.15 | 10,823.19 | 36.24 | 0.00 |
| Delaware | East | 44 | 27,451.07 | 9,977.37 | 36.35 | 0.63 |

## Q8 - Customer Segment Performance

| segment | customers | orders | sales_usd | sales_share_pct | profit_usd | profit_margin_pct | avg_order_value_usd |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Consumer | 409 | 2586 | 1,161,401.34 | 50.56 | 134,119.21 | 11.55 | 449.11 |
| Corporate | 236 | 1514 | 706,146.37 | 30.74 | 91,979.13 | 13.03 | 466.41 |
| Home Office | 148 | 909 | 429,371.78 | 18.69 | 60,310.74 | 14.05 | 472.36 |

## Q9 - Top 10 Customers by Total Profit

| profit_rank | customer_id | customer_name | segment | orders | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | TC-20980 | Tamara Chand | Corporate | 5 | 19,052.22 | 8,981.32 | 47.14 | 11.67 |
| 2 | RB-19360 | Raymond Buch | Consumer | 6 | 15,117.34 | 6,976.10 | 46.15 | 9.44 |
| 3 | SC-20095 | Sanjit Chand | Consumer | 9 | 14,142.33 | 5,757.41 | 40.71 | 6.36 |
| 4 | HL-15040 | Hunter Lopez | Consumer | 6 | 12,873.30 | 5,622.43 | 43.68 | 1.82 |
| 5 | AB-10105 | Adrian Barton | Consumer | 10 | 14,473.57 | 5,444.81 | 37.62 | 24.00 |
| 6 | TA-21385 | Tom Ashbrook | Home Office | 4 | 14,595.62 | 4,703.79 | 32.23 | 8.00 |
| 7 | CM-12385 | Christopher Martinez | Consumer | 4 | 8,954.02 | 3,899.89 | 43.55 | 12.00 |
| 8 | KD-16495 | Keith Dawkins | Corporate | 12 | 8,181.26 | 3,038.63 | 37.14 | 8.75 |
| 9 | AR-10540 | Andy Reiter | Consumer | 6 | 6,608.45 | 2,884.62 | 43.65 | 6.67 |
| 10 | DR-12940 | Daniel Raglin | Home Office | 8 | 8,350.87 | 2,869.08 | 34.36 | 15.38 |

## Q10 - Repeat Buyers & Order Frequency Distribution

| freq_bucket | customers | customer_share_pct | sales_usd | sales_share_pct |
| --- | --- | --- | --- | --- |
| 1 Order (One-Time) | 12 | 1.51 | 5,167.64 | 0.22 |
| 2-5 Orders | 317 | 39.97 | 610,904.93 | 26.60 |
| 6-10 Orders | 415 | 52.33 | 1,407,269.14 | 61.27 |
| >10 Orders (VIP) | 49 | 6.18 | 273,577.78 | 11.91 |

## Q11 - Pareto Concentration by Customer Quintile

| customer_tier | customers | sales_usd | sales_share_pct | cumulative_sales_pct | profit_usd |
| --- | --- | --- | --- | --- | --- |
| Quintile 1 (Top 20%) | 159 | 1,105,782.95 | 48.14 | 48.14 | 170,451.40 |
| Quintile 2 | 159 | 538,383.89 | 23.44 | 71.58 | 45,037.63 |
| Quintile 3 | 159 | 358,636.20 | 15.61 | 87.20 | 42,518.89 |
| Quintile 4 | 158 | 210,547.51 | 9.17 | 96.36 | 18,074.54 |
| Quintile 5 (Bottom 20%) | 158 | 83,568.93 | 3.64 | 100.00 | 10,326.62 |

## Q12 - Priority Loss-Recovery Targets (Region x Sub-Category)

| region | sub_category | line_items | sales_usd | profit_usd | profit_margin_pct | avg_discount_pct | loss_row_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| East | Tables | 80 | 39,139.81 | -11,025.38 | -28.17 | 37.38 | 97.50 |
| South | Tables | 51 | 43,916.19 | -4,623.06 | -10.53 | 22.25 | 52.94 |
| Central | Furnishings | 205 | 15,254.37 | -3,906.22 | -25.61 | 40.39 | 67.32 |
| Central | Tables | 72 | 39,154.97 | -3,559.65 | -9.09 | 26.25 | 68.06 |
| Central | Appliances | 123 | 23,582.03 | -2,638.62 | -11.19 | 44.88 | 54.47 |
| Central | Bookcases | 50 | 24,157.18 | -1,997.90 | -8.27 | 23.28 | 72.00 |
| West | Bookcases | 80 | 36,004.12 | -1,646.51 | -4.57 | 22.88 | 40.00 |
| Central | Machines | 21 | 26,797.38 | -1,486.07 | -5.55 | 32.86 | 42.86 |
| South | Machines | 18 | 53,890.96 | -1,438.89 | -2.67 | 33.33 | 66.67 |
| East | Bookcases | 70 | 43,819.33 | -1,167.63 | -2.66 | 22.00 | 47.14 |
| East | Supplies | 56 | 10,760.12 | -1,155.14 | -10.74 | 6.79 | 17.86 |
| Central | Binders | 366 | 56,923.28 | -1,043.64 | -1.83 | 50.93 | 63.66 |
