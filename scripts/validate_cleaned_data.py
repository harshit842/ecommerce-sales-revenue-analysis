"""Automated Data Quality Validation Suite for Day 2.

Verifies data/cleaned/superstore_cleaned.csv against strict schema, format,
uniqueness, business-rule, and raw-vs-cleaned financial reconciliation checks.
Exits non-zero if any assertion fails (CI-ready).
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "Sample - Superstore.csv"
CLEAN_PATH = ROOT / "data" / "cleaned" / "superstore_cleaned.csv"

EXPECTED_ROWS = 9993
EXPECTED_COLS = 30
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
YEAR_MONTH_RE = re.compile(r"^\d{4}-\d{2}$")
VALID_DISCOUNT_BANDS = {"0% (No Discount)", "1-10%", "11-20%", "21-40%", ">40%"}


def main() -> None:
    assert CLEAN_PATH.exists(), f"Missing cleaned file: {CLEAN_PATH}"

    with RAW_PATH.open("r", encoding="cp1252", newline="") as f:
        raw_rows = list(csv.DictReader(f))
        raw_cols = list(raw_rows[0].keys())

    with CLEAN_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        clean_rows = list(reader)
        clean_cols = list(reader.fieldnames or [])

    # 1. Shape checks
    assert len(clean_rows) == EXPECTED_ROWS, f"Expected {EXPECTED_ROWS} rows, got {len(clean_rows)}"
    assert len(clean_cols) == EXPECTED_COLS, f"Expected {EXPECTED_COLS} cols, got {len(clean_cols)}"

    # 2. Null, whitespace, and non-breaking space checks
    for idx, row in enumerate(clean_rows, start=1):
        for col in clean_cols:
            val = row[col]
            assert val != "", f"Empty value in row {idx}, col '{col}'"
            assert val == val.strip(), f"Outer whitespace in row {idx}, col '{col}'"
            assert "\u00a0" not in val, f"NBSP character in row {idx}, col '{col}'"

    # 3. Uniqueness check (excluding Row ID)
    no_id_cols = [c for c in raw_cols if c != "Row ID"]
    seen = {tuple(r[c] for c in no_id_cols) for r in clean_rows}
    assert len(seen) == len(clean_rows), "Duplicate business rows detected in cleaned dataset!"

    # 4. Format & business-rule checks
    for idx, row in enumerate(clean_rows, start=1):
        assert len(row["Postal Code"]) == 5 and row["Postal Code"].isdigit(), (
            f"Invalid Postal Code '{row['Postal Code']}' at row {idx}"
        )
        assert ISO_DATE_RE.match(row["Order Date"]), f"Bad Order Date '{row['Order Date']}' at row {idx}"
        assert ISO_DATE_RE.match(row["Ship Date"]), f"Bad Ship Date '{row['Ship Date']}' at row {idx}"
        assert YEAR_MONTH_RE.match(row["Order YearMonth"]), f"Bad Order YearMonth at row {idx}"

        ship_days = int(row["Shipping Days"])
        assert 0 <= ship_days <= 30, f"Unexpected Shipping Days={ship_days} at row {idx}"

        discount = float(row["Discount"])
        assert 0.0 <= discount <= 1.0, f"Invalid Discount={discount} at row {idx}"
        assert row["Discount Band"] in VALID_DISCOUNT_BANDS, f"Unknown Discount Band at row {idx}"

        qty = int(row["Quantity"])
        assert qty > 0, f"Non-positive Quantity={qty} at row {idx}"

        sales = float(row["Sales"])
        assert sales > 0, f"Non-positive Sales={sales} at row {idx}"

    # 5. Financial reconciliation: raw minus the single removed duplicate (Row ID 3407)
    raw_sales = sum(float(r["Sales"]) for r in raw_rows if r["Row ID"] != "3407")
    raw_profit = sum(float(r["Profit"]) for r in raw_rows if r["Row ID"] != "3407")
    clean_sales = sum(float(r["Sales"]) for r in clean_rows)
    clean_profit = sum(float(r["Profit"]) for r in clean_rows)

    assert abs(raw_sales - clean_sales) < 0.01, f"Sales mismatch: raw={raw_sales}, clean={clean_sales}"
    assert abs(raw_profit - clean_profit) < 0.01, f"Profit mismatch: raw={raw_profit}, clean={clean_profit}"

    print("=== Day 2 Data Quality Validation: ALL CHECKS PASSED ===")
    print(f"Rows verified:         {len(clean_rows)} x {len(clean_cols)} columns")
    print("Duplicates remaining:  0")
    print("Null / NBSP / WS errs: 0")
    print("Invalid ZIP / Dates:   0")
    print(f"Sales reconciled:      ${clean_sales:,.2f} (diff: ${abs(raw_sales - clean_sales):.4f})")
    print(f"Profit reconciled:     ${clean_profit:,.2f} (diff: ${abs(raw_profit - clean_profit):.4f})")


if __name__ == "__main__":
    main()
