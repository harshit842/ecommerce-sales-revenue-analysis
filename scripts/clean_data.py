"""Day 2: Data Cleaning & Feature Engineering Pipeline.

Reads data/raw/Sample - Superstore.csv (cp1252 encoded), fixes data quality
issues, adds business-ready derived columns, and writes UTF-8 output to
data/cleaned/superstore_cleaned.csv.

Runs using only Python standard library so it works in any environment.
"""

from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "Sample - Superstore.csv"
CLEAN_PATH = ROOT / "data" / "cleaned" / "superstore_cleaned.csv"

TEXT_COLS = {
    "Order ID",
    "Ship Mode",
    "Customer ID",
    "Customer Name",
    "Segment",
    "Country",
    "City",
    "State",
    "Postal Code",
    "Region",
    "Product ID",
    "Category",
    "Sub-Category",
    "Product Name",
}


def get_discount_band(discount: float) -> str:
    if discount == 0:
        return "0% (No Discount)"
    if discount <= 0.10:
        return "1-10%"
    if discount <= 0.20:
        return "11-20%"
    if discount <= 0.40:
        return "21-40%"
    return ">40%"


def clean_text(value: str) -> str:
    # Replace non-breaking spaces and collapse stray outer whitespace.
    return value.replace("\u00a0", " ").strip()


def main() -> None:
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)

    # cp1252 properly decodes Windows smart quotes (\x93/\x94) present in product names.
    with RAW_PATH.open("r", encoding="cp1252", newline="") as f:
        reader = csv.DictReader(f)
        raw_rows = list(reader)
        base_cols = list(reader.fieldnames or [])

    no_id_cols = [c for c in base_cols if c != "Row ID"]
    seen_keys: set[tuple[str, ...]] = set()
    cleaned_rows: list[dict[str, str | int | float]] = []

    duplicates_removed = 0
    postal_padded = 0
    whitespace_fixed = 0
    nbsp_fixed = 0

    for row in raw_rows:
        cleaned: dict[str, str | int | float] = {}

        for col in base_cols:
            val = row[col]
            if "\u00a0" in val:
                nbsp_fixed += 1
            if val != val.strip():
                whitespace_fixed += 1
            cleaned[col] = clean_text(val) if col in TEXT_COLS else val.strip()

        # Preserve leading zeros in US ZIP codes (e.g., 5408 -> 05408).
        postal = str(cleaned["Postal Code"])
        if len(postal) < 5:
            postal_padded += 1
            cleaned["Postal Code"] = postal.zfill(5)

        # Deduplicate exact line-item matches ignoring Row ID.
        dedup_key = tuple(str(cleaned[c]) for c in no_id_cols)
        if dedup_key in seen_keys:
            duplicates_removed += 1
            continue
        seen_keys.add(dedup_key)

        # Parse dates into ISO YYYY-MM-DD for clean SQL & Power BI sorting.
        order_dt = dt.datetime.strptime(str(cleaned["Order Date"]), "%m/%d/%Y").date()
        ship_dt = dt.datetime.strptime(str(cleaned["Ship Date"]), "%m/%d/%Y").date()
        shipping_days = (ship_dt - order_dt).days

        if shipping_days < 0:
            raise ValueError(f"Negative shipping delay in Order ID {cleaned['Order ID']}")

        sales = float(cleaned["Sales"])
        quantity = int(cleaned["Quantity"])
        discount = float(cleaned["Discount"])
        profit = float(cleaned["Profit"])

        profit_margin_pct = round((profit / sales) * 100, 2) if sales != 0 else 0.0
        is_profitable = 1 if profit > 0 else 0
        unit_price = round(sales / quantity, 2) if quantity > 0 else 0.0

        cleaned["Row ID"] = int(cleaned["Row ID"])
        cleaned["Order Date"] = order_dt.isoformat()
        cleaned["Ship Date"] = ship_dt.isoformat()
        cleaned["Sales"] = round(sales, 4)
        cleaned["Quantity"] = quantity
        cleaned["Discount"] = round(discount, 4)
        cleaned["Profit"] = round(profit, 4)

        # Engineered analytical columns.
        cleaned["Order Year"] = order_dt.year
        cleaned["Order Quarter"] = f"Q{(order_dt.month - 1) // 3 + 1}"
        cleaned["Order Month"] = order_dt.month
        cleaned["Order YearMonth"] = order_dt.strftime("%Y-%m")
        cleaned["Shipping Days"] = shipping_days
        cleaned["Unit Price"] = unit_price
        cleaned["Profit Margin Pct"] = profit_margin_pct
        cleaned["Discount Band"] = get_discount_band(discount)
        cleaned["Is Profitable"] = is_profitable

        cleaned_rows.append(cleaned)

    out_cols = base_cols + [
        "Order Year",
        "Order Quarter",
        "Order Month",
        "Order YearMonth",
        "Shipping Days",
        "Unit Price",
        "Profit Margin Pct",
        "Discount Band",
        "Is Profitable",
    ]

    with CLEAN_PATH.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=out_cols)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    total_sales = sum(float(r["Sales"]) for r in cleaned_rows)
    total_profit = sum(float(r["Profit"]) for r in cleaned_rows)
    loss_rows = sum(1 for r in cleaned_rows if float(r["Profit"]) < 0)
    unique_orders = len({str(r["Order ID"]) for r in cleaned_rows})
    unique_customers = len({str(r["Customer ID"]) for r in cleaned_rows})
    avg_ship_days = sum(int(r["Shipping Days"]) for r in cleaned_rows) / len(cleaned_rows)

    print("=== Day 2 Data Cleaning Summary ===")
    print(f"Raw rows:              {len(raw_rows)}")
    print(f"Duplicates removed:    {duplicates_removed}")
    print(f"Clean rows written:    {len(cleaned_rows)} x {len(out_cols)} columns")
    print(f"Postal codes padded:   {postal_padded}")
    print(f"Whitespace cells trim: {whitespace_fixed}")
    print(f"NBSP cells cleaned:    {nbsp_fixed}")
    print(f"Unique orders:         {unique_orders}")
    print(f"Unique customers:      {unique_customers}")
    print(f"Total Sales (USD):     ${total_sales:,.2f}")
    print(f"Total Profit (USD):    ${total_profit:,.2f}")
    print(f"Overall Margin:        {(total_profit / total_sales) * 100:.2f}%")
    print(f"Loss-making rows:      {loss_rows} ({loss_rows / len(cleaned_rows) * 100:.2f}%)")
    print(f"Avg Shipping Days:     {avg_ship_days:.2f}")
    print(f"Output saved to:       {CLEAN_PATH}")


if __name__ == "__main__":
    main()
