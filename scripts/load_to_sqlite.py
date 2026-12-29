"""Day 3: Load cleaned Superstore CSV into a SQLite analytical database.

Creates data/superstore.db using sql/00_schema.sql, bulk-inserts all 9,993
cleaned rows with proper data types, and verifies row counts & financial totals.
"""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT / "data" / "cleaned" / "superstore_cleaned.csv"
SCHEMA_SQL = ROOT / "sql" / "00_schema.sql"
DB_PATH = ROOT / "data" / "superstore.db"


def main() -> None:
    assert CLEAN_CSV.exists(), f"Cleaned CSV not found: {CLEAN_CSV}. Run scripts/clean_data.py first."
    assert SCHEMA_SQL.exists(), f"Schema SQL not found: {SCHEMA_SQL}"

    if DB_PATH.exists():
        DB_PATH.unlink()

    with CLEAN_CSV.open("r", encoding="utf-8", newline="") as f:
        csv_rows = list(csv.DictReader(f))

    records = [
        (
            int(r["Row ID"]),
            r["Order ID"],
            r["Order Date"],
            r["Ship Date"],
            r["Ship Mode"],
            r["Customer ID"],
            r["Customer Name"],
            r["Segment"],
            r["Country"],
            r["City"],
            r["State"],
            r["Postal Code"],
            r["Region"],
            r["Product ID"],
            r["Category"],
            r["Sub-Category"],
            r["Product Name"],
            float(r["Sales"]),
            int(r["Quantity"]),
            float(r["Discount"]),
            float(r["Profit"]),
            int(r["Order Year"]),
            r["Order Quarter"],
            int(r["Order Month"]),
            r["Order YearMonth"],
            int(r["Shipping Days"]),
            float(r["Unit Price"]),
            float(r["Profit Margin Pct"]),
            r["Discount Band"],
            int(r["Is Profitable"]),
        )
        for r in csv_rows
    ]

    conn = sqlite3.connect(DB_PATH)
    try:
        conn.executescript(SCHEMA_SQL.read_text(encoding="utf-8"))
        conn.executemany(
            """
            INSERT INTO orders VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            records,
        )
        conn.commit()

        row_count, total_sales, total_profit, unique_orders, unique_customers = conn.execute(
            """
            SELECT
                COUNT(*),
                ROUND(SUM(sales), 2),
                ROUND(SUM(profit), 2),
                COUNT(DISTINCT order_id),
                COUNT(DISTINCT customer_id)
            FROM orders
            """
        ).fetchone()

        assert row_count == len(csv_rows), f"Row count mismatch: DB={row_count}, CSV={len(csv_rows)}"
    finally:
        conn.close()

    size_mb = DB_PATH.stat().st_size / (1024 * 1024)
    print("=== Day 3 SQLite Database Load Complete ===")
    print(f"Database path:     {DB_PATH} ({size_mb:.2f} MB)")
    print(f"Rows inserted:     {row_count}")
    print(f"Unique orders:     {unique_orders}")
    print(f"Unique customers:  {unique_customers}")
    print(f"Total Sales (USD): ${total_sales:,.2f}")
    print(f"Total Profit (USD):${total_profit:,.2f}")


if __name__ == "__main__":
    main()
