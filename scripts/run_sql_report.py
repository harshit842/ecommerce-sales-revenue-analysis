"""Day 3: Execute sql/01_core_kpis.sql and export verified Markdown results.

Reads titled SQL blocks from sql/01_core_kpis.sql, executes each against
data/superstore.db, prints summary tables, and writes docs/sql_core_kpis_results.md.
"""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "superstore.db"
SQL_PATH = ROOT / "sql" / "01_core_kpis.sql"
OUT_MD = ROOT / "docs" / "sql_core_kpis_results.md"

TITLE_RE = re.compile(r"-- \[TITLE: (.+?)\]\s*\n(.*?;)", re.DOTALL)


def to_markdown_table(headers: list[str], rows: list[tuple]) -> str:
    header_line = "| " + " | ".join(headers) + " |"
    sep_line = "| " + " | ".join("---" for _ in headers) + " |"
    body_lines = []
    for row in rows:
        formatted = []
        for val in row:
            if val is None:
                formatted.append("—")
            elif isinstance(val, float):
                formatted.append(f"{val:,.2f}")
            else:
                formatted.append(str(val))
        body_lines.append("| " + " | ".join(formatted) + " |")
    return "\n".join([header_line, sep_line, *body_lines])


def main() -> None:
    assert DB_PATH.exists(), f"Database not found: {DB_PATH}. Run scripts/load_to_sqlite.py first."
    sql_text = SQL_PATH.read_text(encoding="utf-8")
    blocks = TITLE_RE.findall(sql_text)
    assert blocks, "No titled SQL query blocks found."

    md_parts = [
        "# Day 3: Core SQL KPI Results (Q1–Q4)",
        "",
        "Generated automatically by [scripts/run_sql_report.py](../scripts/run_sql_report.py) "
        "executing [sql/01_core_kpis.sql](../sql/01_core_kpis.sql) against `data/superstore.db` "
        "(`9,993` cleaned rows, `2014–2017`).",
        "",
    ]

    conn = sqlite3.connect(DB_PATH)
    try:
        for title, query in blocks:
            cur = conn.execute(query)
            headers = [d[0] for d in cur.description]
            rows = cur.fetchall()
            table = to_markdown_table(headers, rows)
            md_parts.extend([f"## {title}", "", table, ""])
            print(f"\n=== {title} ({len(rows)} row(s)) ===")
            print(table)
    finally:
        conn.close()

    OUT_MD.write_text("\n".join(md_parts), encoding="utf-8")
    print(f"\nSaved verified Markdown report to: {OUT_MD}")


if __name__ == "__main__":
    main()
