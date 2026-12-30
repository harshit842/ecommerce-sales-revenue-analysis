-- Day 4: Advanced SQL Business Analysis (Q5 - Q12)
-- Database: SQLite (data/superstore.db, table: orders)
-- Concepts: CTEs, RANK(), DENSE_RANK(), NTILE(), running totals, CASE WHEN, HAVING
-- Note: Product rankings group by product_name (not product_id alone) due to the
-- Day 2 finding that 32 product_ids map to 2 different product_names.

-- ============================================================================
-- Q5a: Top 10 Most Profitable Products
-- ============================================================================
-- [TITLE: Q5a - Top 10 Most Profitable Products]
WITH product_summary AS (
    SELECT
        product_name,
        category,
        sub_category,
        SUM(quantity)                                AS units_sold,
        ROUND(SUM(sales), 2)                         AS sales_usd,
        ROUND(SUM(profit), 2)                        AS profit_usd,
        ROUND((SUM(profit) / SUM(sales)) * 100.0, 2) AS profit_margin_pct,
        ROUND(AVG(discount) * 100.0, 2)              AS avg_discount_pct,
        RANK() OVER (ORDER BY SUM(profit) DESC)      AS profit_rank
    FROM orders
    GROUP BY product_name, category, sub_category
)
SELECT
    profit_rank,
    product_name,
    sub_category,
    units_sold,
    sales_usd,
    profit_usd,
    profit_margin_pct,
    avg_discount_pct
FROM product_summary
WHERE profit_rank <= 10
ORDER BY profit_rank;

-- ============================================================================
-- Q5b: Top 10 Biggest Loss-Making Products
-- ============================================================================
-- [TITLE: Q5b - Top 10 Biggest Loss-Making Products]
WITH product_losses AS (
    SELECT
        product_name,
        category,
        sub_category,
        SUM(quantity)                                AS units_sold,
        ROUND(SUM(sales), 2)                         AS sales_usd,
        ROUND(SUM(profit), 2)                        AS profit_usd,
        ROUND((SUM(profit) / SUM(sales)) * 100.0, 2) AS profit_margin_pct,
        ROUND(AVG(discount) * 100.0, 2)              AS avg_discount_pct,
        RANK() OVER (ORDER BY SUM(profit) ASC)       AS loss_rank
    FROM orders
    GROUP BY product_name, category, sub_category
)
SELECT
    loss_rank,
    product_name,
    sub_category,
    units_sold,
    sales_usd,
    profit_usd,
    profit_margin_pct,
    avg_discount_pct
FROM product_losses
WHERE loss_rank <= 10
ORDER BY loss_rank;

-- ============================================================================
-- Q6: Discount Band Impact on Profitability & Loss Rate
-- ============================================================================
-- [TITLE: Q6 - Discount Band vs Profit Margin & Loss Rate]
SELECT
    discount_band,
    COUNT(*)                                         AS line_items,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS row_share_pct,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(
        100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    )                                                AS loss_row_pct
FROM orders
GROUP BY discount_band
ORDER BY
    CASE discount_band
        WHEN '0% (No Discount)' THEN 1
        WHEN '1-10%'            THEN 2
        WHEN '11-20%'           THEN 3
        WHEN '21-40%'           THEN 4
        WHEN '>40%'             THEN 5
    END;

-- ============================================================================
-- Q7a: Region-Level Performance & Profit Margin
-- ============================================================================
-- [TITLE: Q7a - Region Performance]
SELECT
    region,
    COUNT(DISTINCT order_id)                         AS orders,
    COUNT(DISTINCT state)                            AS states_count,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(100.0 * SUM(sales) / (SELECT SUM(sales) FROM orders), 2) AS sales_share_pct,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct,
    ROUND(
        100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    )                                                AS loss_row_pct
FROM orders
GROUP BY region
ORDER BY profit_usd DESC;

-- ============================================================================
-- Q7b: Bottom 10 States by Total Profit (Unprofitable Markets)
-- ============================================================================
-- [TITLE: Q7b - Bottom 10 States (Biggest Losses)]
SELECT
    state,
    region,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct
FROM orders
GROUP BY state, region
HAVING SUM(profit) < 0
ORDER BY profit_usd ASC
LIMIT 10;

-- ============================================================================
-- Q7c: Top 10 States by Total Profit
-- ============================================================================
-- [TITLE: Q7c - Top 10 States by Profit]
SELECT
    state,
    region,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct
FROM orders
GROUP BY state, region
ORDER BY profit_usd DESC
LIMIT 10;

-- ============================================================================
-- Q8: Customer Segment Performance
-- ============================================================================
-- [TITLE: Q8 - Customer Segment Performance]
SELECT
    segment,
    COUNT(DISTINCT customer_id)                      AS customers,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(100.0 * SUM(sales) / (SELECT SUM(sales) FROM orders), 2) AS sales_share_pct,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(SUM(sales) / COUNT(DISTINCT order_id), 2)  AS avg_order_value_usd
FROM orders
GROUP BY segment
ORDER BY sales_usd DESC;

-- ============================================================================
-- Q9: Top 10 Customers by Total Profit
-- ============================================================================
-- [TITLE: Q9 - Top 10 Customers by Total Profit]
SELECT
    DENSE_RANK() OVER (ORDER BY SUM(profit) DESC)    AS profit_rank,
    customer_id,
    customer_name,
    segment,
    COUNT(DISTINCT order_id)                         AS orders,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct
FROM orders
GROUP BY customer_id, customer_name, segment
ORDER BY profit_rank
LIMIT 10;

-- ============================================================================
-- Q10: Repeat Customer Rate & Order Frequency Buckets
-- ============================================================================
-- [TITLE: Q10 - Repeat Buyers & Order Frequency Distribution]
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(DISTINCT order_id) AS order_count,
        SUM(sales)               AS total_sales
    FROM orders
    GROUP BY customer_id
),
bucketed AS (
    SELECT
        customer_id,
        order_count,
        total_sales,
        CASE
            WHEN order_count = 1              THEN '1 Order (One-Time)'
            WHEN order_count BETWEEN 2 AND 5  THEN '2-5 Orders'
            WHEN order_count BETWEEN 6 AND 10 THEN '6-10 Orders'
            ELSE '>10 Orders (VIP)'
        END AS freq_bucket
    FROM customer_orders
)
SELECT
    freq_bucket,
    COUNT(*)                                         AS customers,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customer_orders), 2) AS customer_share_pct,
    ROUND(SUM(total_sales), 2)                       AS sales_usd,
    ROUND(100.0 * SUM(total_sales) / (SELECT SUM(total_sales) FROM customer_orders), 2) AS sales_share_pct
FROM bucketed
GROUP BY freq_bucket
ORDER BY
    CASE freq_bucket
        WHEN '1 Order (One-Time)' THEN 1
        WHEN '2-5 Orders'         THEN 2
        WHEN '6-10 Orders'        THEN 3
        ELSE 4
    END;

-- ============================================================================
-- Q11: Pareto 80/20 Concentration Check (Customer Quintiles via NTILE(5))
-- ============================================================================
-- [TITLE: Q11 - Pareto Concentration by Customer Quintile]
WITH customer_rev AS (
    SELECT
        customer_id,
        SUM(sales)  AS sales,
        SUM(profit) AS profit
    FROM orders
    GROUP BY customer_id
),
ranked AS (
    SELECT
        customer_id,
        sales,
        profit,
        NTILE(5) OVER (ORDER BY sales DESC) AS rev_quintile
    FROM customer_rev
),
summary AS (
    SELECT
        rev_quintile,
        COUNT(*)             AS customers,
        ROUND(SUM(sales), 2) AS sales_usd,
        ROUND(SUM(profit), 2) AS profit_usd
    FROM ranked
    GROUP BY rev_quintile
)
SELECT
    'Quintile ' || rev_quintile || CASE WHEN rev_quintile = 1 THEN ' (Top 20%)' WHEN rev_quintile = 5 THEN ' (Bottom 20%)' ELSE '' END AS customer_tier,
    customers,
    sales_usd,
    ROUND(100.0 * sales_usd / (SELECT SUM(sales_usd) FROM summary), 2) AS sales_share_pct,
    ROUND(
        100.0 * SUM(sales_usd) OVER (ORDER BY rev_quintile)
        / (SELECT SUM(sales_usd) FROM summary), 2
    ) AS cumulative_sales_pct,
    profit_usd
FROM summary
ORDER BY rev_quintile;

-- ============================================================================
-- Q12: Priority Discount-Cap Targets (Region x Sub-Category Loss > $1,000)
-- ============================================================================
-- [TITLE: Q12 - Priority Loss-Recovery Targets (Region x Sub-Category)]
SELECT
    region,
    sub_category,
    COUNT(*)                                         AS line_items,
    ROUND(SUM(sales), 2)                             AS sales_usd,
    ROUND(SUM(profit), 2)                            AS profit_usd,
    ROUND((SUM(profit) / SUM(sales)) * 100.0, 2)     AS profit_margin_pct,
    ROUND(AVG(discount) * 100.0, 2)                  AS avg_discount_pct,
    ROUND(
        100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 2
    )                                                AS loss_row_pct
FROM orders
GROUP BY region, sub_category
HAVING SUM(profit) < -1000
ORDER BY profit_usd ASC;
