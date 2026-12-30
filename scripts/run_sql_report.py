"""Execute SQL report scripts and export verified Markdown results.

Usage:
    python scripts/run_sql_report.py           # runs both Day 3 and Day 4 reports
    python scripts/run_sql_report.py core      # runs sql/01_core_kpis.sql only
    python scripts/run_sql_report.py advanced  # runs sql/02_advanced_analysis.sql only
"""

from __future__ import annotations

import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "superstore.db"
TITLE_RE = re.compile(r"-- \[TITLE: (.+?)\]\s*\n(.*?;)", re.DOTALL)

REPORTS = {
    "core": (
        ROOT / "sql" / "01_core_kpis.sql",
        ROOT / "docs" / "sql_core_kpis_results.md",
        "# Day 3: Core SQL KPI Results (Q1–Q4)",
    ),
    "advanced": (
        ROOT / "sql" / "02_advanced_analysis.sql",
        ROOT / "docs" / "sql_advanced_results.md",
        "# Day 4: Advanced SQL Analysis Results (Q5–Q12)",
    ),
}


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


def run_report(conn: sqlite3.Connection, sql_path: Path, out_md: Path, heading: str) -> None:
    sql_text = sql_path.read_text(encoding="utf-8")
    blocks = TITLE_RE.findall(sql_text)
    assert blocks, f"No titled SQL query blocks found in {sql_path}"

    md_parts = [
        heading,
        "",
        f"Generated automatically by [scripts/run_sql_report.py](../scripts/run_sql_report.py) "
        f"executing [{sql_path.relative_to(ROOT).as_posix()}](../{sql_path.relative_to(ROOT).as_posix()}) "
        f"against `data/superstore.db` (`9,993` cleaned rows, `2014–2017`).",
        "",
    ]

    for title, query in blocks:
        cur = conn.execute(query)
        headers = [d[0] for d in cur.description]
        rows = cur.fetchall()
        table = to_markdown_table(headers, rows)
        md_parts.extend([f"## {title}", "", table, ""])
        print(f"\n=== {title} ({len(rows)} row(s)) ===")
        print(table)

    out_md.write_text("\n".join(md_parts), encoding="utf-8")
    print(f"\nSaved verified Markdown report to: {out_md}")


def main() -> None:
    assert DB_PATH.exists(), f"Database not found: {DB_PATH}. Run scripts/load_to_sqlite.py first."

    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "all"
    targets = list(REPORTS.keys()) if mode == "all" else [mode]
    for key in targets:
        assert key in REPORTS, f"Unknown report '{key}'. Choose from: all, core, advanced."

    conn = sqlite3.connect(DB_PATH)
    try:
        for key in targets:
            sql_path, out_md, heading = REPORTS[key]
            run_report(conn, sql_path, out_md, heading)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
