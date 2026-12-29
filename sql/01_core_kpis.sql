-- Day 3: Core Business KPI Queries (Q1 - Q4)
-- Database: SQLite (data/superstore.db, table: orders)
-- Grain: 9,993 cleaned line-item rows (2014-01-03 to 2017-12-30)

-- ============================================================================
-- Q1: Executive Overall KPIs
-- ============================================================================
-- [TITLE: Q1 - Executive Overall KPIs]
SELECT
    COUNT(*)                                                AS line_items,
    COUNT(DISTINCT order_id)                                AS total_orders,
    COUNT(DISTINCT customer_id)                             AS total_customers,
    SUM(quantity)                                           AS total_units_sold,
    ROUND(SUM(sales), 2)                                    AS total_sales_usd,
    ROUND(SUM(profit), 2)                                   AS total_profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)            AS profit_margin_pct,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2)         AS avg_order_value_usd,
    ROUND(SUM(profit) / COUNT(DISTINCT order_id), 2)        AS avg_profit_per_order_usd,
    ROUND(AVG(shipping_days), 2)                            AS avg_shipping_days,
    SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END)             AS loss_line_items,
    ROUND(
        100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    )                                                       AS loss_line_item_pct
FROM orders;

-- ============================================================================
-- Q2a: Yearly Sales, Profit & YoY Growth (using CTE + LAG window function)
-- ============================================================================
-- [TITLE: Q2a - Yearly Performance & YoY Growth]
WITH yearly AS (
    SELECT
        order_year,
        COUNT(DISTINCT order_id)                     AS orders,
        COUNT(DISTINCT customer_id)                  AS active_customers,
        ROUND(SUM(sales), 2)                         AS sales_usd,
        ROUND(SUM(profit), 2)                        AS profit_usd,
        ROUND((SUM(profit) / SUM(sales)) * 100.0, 2) AS profit_margin_pct
    FROM orders
    GROUP BY order_year
)
SELECT
    order_year,
    orders,
    active_customers,
    sales_usd,
    ROUND(
        (sales_usd - LAG(sales_usd) OVER (ORDER BY order_year))
        / LAG(sales_usd) OVER (ORDER BY order_year) * 100.0, 2
    )                                                AS yoy_sales_growth_pct,
    profit_usd,
    ROUND(
        (profit_usd - LAG(profit_usd) OVER (ORDER BY order_year))
        / LAG(profit_usd) OVER (ORDER BY order_year) * 100.0, 2
    )                                                AS yoy_profit_growth_pct,
    profit_margin_pct
FROM yearly
ORDER BY order_year;

-- ============================================================================
-- Q2b: Quarterly Sales & Profit Trend (Seasonality across all years)
-- ============================================================================
-- [TITLE: Q2b - Quarterly Seasonality (All Years Combined)]
SELECT
    order_quarter,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(
        100.0 * SUM(sales) / (SELECT SUM(sales) FROM orders), 2
    )                                                AS sales_share_pct,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct
FROM orders
GROUP BY order_quarter
ORDER BY order_quarter;

-- ============================================================================
-- Q2c: Monthly Seasonality (All Years Combined)
-- ============================================================================
-- [TITLE: Q2c - Monthly Seasonality (All Years Combined)]
SELECT
    order_month,
    CASE order_month
        WHEN 1  THEN 'Jan' WHEN 2  THEN 'Feb' WHEN 3  THEN 'Mar'
        WHEN 4  THEN 'Apr' WHEN 5  THEN 'May' WHEN 6  THEN 'Jun'
        WHEN 7  THEN 'Jul' WHEN 8  THEN 'Aug' WHEN 9  THEN 'Sep'
        WHEN 10 THEN 'Oct' WHEN 11 THEN 'Nov' WHEN 12 THEN 'Dec'
    END                                              AS month_name,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct
FROM orders
GROUP BY order_month
ORDER BY order_month;

-- ============================================================================
-- Q3: Shipping Mode Performance & Turnaround Time
-- ============================================================================
-- [TITLE: Q3 - Shipping Mode Performance]
SELECT
    ship_mode,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(
        100.0 * COUNT(DISTINCT order_id)
        / (SELECT COUNT(DISTINCT order_id) FROM orders), 2
    )                                                AS order_share_pct,
    MIN(shipping_days)                               AS min_days,
    ROUND(AVG(shipping_days), 2)                     AS avg_days,
    MAX(shipping_days)                               AS max_days,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct
FROM orders
GROUP BY ship_mode
ORDER BY orders DESC;

-- ============================================================================
-- Q4a: Category-Level Sales & Profitability
-- ============================================================================
-- [TITLE: Q4a - Category Performance]
SELECT
    category,
    COUNT(DISTINCT order_id)                         AS orders,
    SUM(quantity)                                    AS units_sold,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(
        100.0 * SUM(sales) / (SELECT SUM(sales) FROM orders), 2
    )                                                AS sales_share_pct,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct
FROM orders
GROUP BY category
ORDER BY profit_usd DESC;

-- ============================================================================
-- Q4b: Sub-Category Sales, Profit, Margin & Loss Rate (Ranked by Profit)
-- ============================================================================
-- [TITLE: Q4b - Sub-Category Profitability Breakdown]
SELECT
    category,
    sub_category,
    SUM(quantity)                                    AS units_sold,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct,
    ROUND(
        100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    )                                                AS loss_row_pct
FROM orders
GROUP BY category, sub_category
ORDER BY profit_usd DESC;
