-- Day 3: SQLite Schema for Sample Superstore (Cleaned)
-- Grain: 1 row per product line item within a customer order (9,993 rows)

DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
    row_id            INTEGER PRIMARY KEY,
    order_id          TEXT    NOT NULL,
    order_date        TEXT    NOT NULL,  -- ISO YYYY-MM-DD
    ship_date         TEXT    NOT NULL,  -- ISO YYYY-MM-DD
    ship_mode         TEXT    NOT NULL,
    customer_id       TEXT    NOT NULL,
    customer_name     TEXT    NOT NULL,
    segment           TEXT    NOT NULL,
    country           TEXT    NOT NULL,
    city              TEXT    NOT NULL,
    state             TEXT    NOT NULL,
    postal_code       TEXT    NOT NULL,  -- Stored as TEXT to keep leading zeros
    region            TEXT    NOT NULL,
    product_id        TEXT    NOT NULL,
    category          TEXT    NOT NULL,
    sub_category      TEXT    NOT NULL,
    product_name      TEXT    NOT NULL,
    sales             REAL    NOT NULL CHECK (sales > 0),
    quantity          INTEGER NOT NULL CHECK (quantity > 0),
    discount          REAL    NOT NULL CHECK (discount >= 0 AND discount <= 1),
    profit            REAL    NOT NULL,
    order_year        INTEGER NOT NULL,
    order_quarter     TEXT    NOT NULL,
    order_month       INTEGER NOT NULL,
    order_year_month  TEXT    NOT NULL,
    shipping_days     INTEGER NOT NULL CHECK (shipping_days >= 0),
    unit_price        REAL    NOT NULL,
    profit_margin_pct REAL    NOT NULL,
    discount_band     TEXT    NOT NULL,
    is_profitable     INTEGER NOT NULL CHECK (is_profitable IN (0, 1))
);

-- Indexes for common analytical filters and joins
CREATE INDEX IF NOT EXISTS idx_orders_order_id     ON orders (order_id);
CREATE INDEX IF NOT EXISTS idx_orders_order_date   ON orders (order_date);
CREATE INDEX IF NOT EXISTS idx_orders_year_month   ON orders (order_year_month);
CREATE INDEX IF NOT EXISTS idx_orders_customer_id  ON orders (customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_region       ON orders (region);
CREATE INDEX IF NOT EXISTS idx_orders_category     ON orders (category, sub_category);
CREATE INDEX IF NOT EXISTS idx_orders_discount     ON orders (discount_band);
