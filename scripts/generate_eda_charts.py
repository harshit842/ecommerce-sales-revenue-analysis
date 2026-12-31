"""Day 5: Generate Publication-Grade Vector EDA Charts (SVG) from SQLite DB.

Queries verified aggregates directly from data/superstore.db and outputs
5 crisp, responsive SVG visualizations into images/ using pure Python stdlib
(zero external plotting dependency required).
"""

from __future__ import annotations

import html
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "superstore.db"
IMG_DIR = ROOT / "images"

FONT = "Segoe UI, Roboto, Helvetica, Arial, sans-serif"
BG = "#ffffff"
BORDER = "#e2e8f0"
GRID = "#f1f5f9"
TEXT_DARK = "#0f172a"
TEXT_MUTED = "#64748b"
BLUE = "#2563eb"
GREEN = "#10b981"
GREEN_DARK = "#047857"
RED = "#ef4444"
RED_DARK = "#b91c1c"
AMBER = "#f59e0b"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def svg_header(width: int, height: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" font-family="{FONT}">',
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>',
        f'  <text x="36" y="42" font-size="20" font-weight="700" fill="{TEXT_DARK}">{esc(title)}</text>',
        f'  <text x="36" y="64" font-size="13" fill="{TEXT_MUTED}">{esc(subtitle)}</text>',
    ]


def svg_footer(source: str = "Source: Sample Superstore (9,993 cleaned rows, 2014–2017) | SQLite + Python") -> list[str]:
    return [
        f'  <text x="36" y="calc_y" font-size="11" fill="#94a3b8">{esc(source)}</text>',
        "</svg>",
    ]


def save_svg(path: Path, lines: list[str], height: int) -> None:
    content = "\n".join(line.replace('y="calc_y"', f'y="{height - 16}"') for line in lines)
    path.write_text(content, encoding="utf-8")
    print(f"Saved {path.name} ({path.stat().st_size:,} bytes)")


def lerp_hex(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> str:
    t = max(0.0, min(1.0, t))
    r = int(round(c1[0] + (c2[0] - c1[0]) * t))
    g = int(round(c1[1] + (c2[1] - c1[1]) * t))
    b = int(round(c1[2] + (c2[2] - c1[2]) * t))
    return f"#{r:02x}{g:02x}{b:02x}"


def chart_monthly_trend(conn: sqlite3.Connection) -> None:
    rows = conn.execute(
        """
        SELECT order_year_month, ROUND(SUM(sales), 2), ROUND(SUM(profit), 2)
        FROM orders
        GROUP BY order_year_month
        ORDER BY order_year_month
        """
    ).fetchall()

    w, h = 980, 440
    pl, pr, pt, pb = 78, 36, 98, 72
    cw, ch = w - pl - pr, h - pt - pb

    max_val = 125000.0
    min_val = -10000.0
    val_range = max_val - min_val

    def y_pos(v: float) -> float:
        return pt + (max_val - v) / val_range * ch

    n = len(rows)
    def x_pos(i: int) -> float:
        return pl + (i / (n - 1)) * cw

    lines = svg_header(
        w,
        h,
        "Monthly Sales vs Profit Trend (2014–2017)",
        "Clear Q4 seasonality every year — November & December drive peak revenue across all 48 months",
    )

    # Highlight Q4 bands for each year
    for yr in ("2014", "2015", "2016", "2017"):
        idxs = [i for i, (ym, _, _) in enumerate(rows) if ym.startswith(yr) and ym[-2:] in ("10", "11", "12")]
        if idxs:
            x0 = x_pos(idxs[0]) - 6
            x1 = x_pos(idxs[-1]) + 6
            lines.append(f'  <rect x="{x0:.1f}" y="{pt}" width="{x1 - x0:.1f}" height="{ch}" fill="#eff6ff" opacity="0.8"/>')
            lines.append(f'  <text x="{(x0+x1)/2:.1f}" y="{pt+14}" text-anchor="middle" font-size="10" font-weight="600" fill="{BLUE}">Q4</text>')

    # Grid lines & Y labels
    for tick in [0, 25000, 50000, 75000, 100000, 125000]:
        y = y_pos(tick)
        stroke = "#94a3b8" if tick == 0 else GRID
        lines.append(f'  <line x1="{pl}" y1="{y:.1f}" x2="{w - pr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="1"/>')
        label = "$0" if tick == 0 else f"${tick // 1000}K"
        lines.append(f'  <text x="{pl - 10}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="{TEXT_MUTED}">{label}</text>')

    sales_pts = " ".join(f"{x_pos(i):.1f},{y_pos(s):.1f}" for i, (_, s, _) in enumerate(rows))
    profit_pts = " ".join(f"{x_pos(i):.1f},{y_pos(p):.1f}" for i, (_, _, p) in enumerate(rows))

    lines.append(f'  <polyline fill="none" stroke="{BLUE}" stroke-width="2.6" points="{sales_pts}"/>')
    lines.append(f'  <polyline fill="none" stroke="{GREEN}" stroke-width="2.4" points="{profit_pts}"/>')

    # Points & peak labels
    peak_idx = max(range(n), key=lambda i: rows[i][1])
    for i, (ym, s, p) in enumerate(rows):
        if ym.endswith("-01") or ym.endswith("-07"):
            lines.append(f'  <text x="{x_pos(i):.1f}" y="{h - pb + 20}" text-anchor="middle" font-size="10.5" fill="{TEXT_MUTED}">{ym}</text>')
        if i == peak_idx:
            lines.append(f'  <circle cx="{x_pos(i):.1f}" cy="{y_pos(s):.1f}" r="5" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>')
            lines.append(
                f'  <text x="{x_pos(i) - 6:.1f}" y="{y_pos(s) - 10:.1f}" text-anchor="end" font-size="11" '
                f'font-weight="700" fill="{BLUE}">Peak {ym}: ${s/1000:.1f}K</text>'
            )
        if p < 0:
            lines.append(f'  <circle cx="{x_pos(i):.1f}" cy="{y_pos(p):.1f}" r="3.5" fill="{RED}"/>')

    # Legend
    lx = w - 255
    lines.append(f'  <rect x="{lx}" y="30" width="14" height="4" rx="2" fill="{BLUE}"/>')
    lines.append(f'  <text x="{lx + 20}" y="36" font-size="12" fill="{TEXT_DARK}">Monthly Sales</text>')
    lines.append(f'  <rect x="{lx + 112}" y="30" width="14" height="4" rx="2" fill="{GREEN}"/>')
    lines.append(f'  <text x="{lx + 132}" y="36" font-size="12" fill="{TEXT_DARK}">Monthly Profit</text>')

    lines.extend(svg_footer())
    save_svg(IMG_DIR / "01_monthly_sales_profit_trend.svg", lines, h)


def chart_discount_cliff(conn: sqlite3.Connection) -> None:
    rows = conn.execute(
        """
        SELECT
            discount_band,
            COUNT(*),
            ROUND(SUM(profit), 2),
            ROUND((SUM(profit) / SUM(sales)) * 100.0, 2),
            ROUND(100.0 * SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) / COUNT(*), 1)
        FROM orders
        GROUP BY discount_band
        ORDER BY CASE discount_band
            WHEN '0% (No Discount)' THEN 1
            WHEN '1-10%' THEN 2
            WHEN '11-20%' THEN 3
            WHEN '21-40%' THEN 4
            WHEN '>40%' THEN 5
        END
        """
    ).fetchall()

    w, h = 920, 450
    pl, pr, pt, pb = 86, 40, 102, 86
    cw, ch = w - pl - pr, h - pt - pb

    max_v, min_v = 380000.0, -145000.0
    v_range = max_v - min_v
    def y_pos(v: float) -> float:
        return pt + (max_v - v) / v_range * ch

    zero_y = y_pos(0)
    lines = svg_header(
        w,
        h,
        "The Discount Cliff: Total Profit by Discount Band",
        "Profit collapses past 20% discount — every single order above 40% discount loses money (100% loss rate)",
    )

    # Grid lines
    for tick in [-100000, 0, 100000, 200000, 300000]:
        y = y_pos(tick)
        stroke = "#64748b" if tick == 0 else GRID
        sw = "1.5" if tick == 0 else "1"
        lines.append(f'  <line x1="{pl}" y1="{y:.1f}" x2="{w - pr}" y2="{y:.1f}" stroke="{stroke}" stroke-width="{sw}"/>')
        lbl = "$0" if tick == 0 else (f"+${tick//1000}K" if tick > 0 else f"-${abs(tick)//1000}K")
        lines.append(f'  <text x="{pl - 12}" y="{y + 4:.1f}" text-anchor="end" font-size="11.5" fill="{TEXT_MUTED}">{lbl}</text>')

    # Bars
    slot = cw / len(rows)
    bw = slot * 0.56
    for i, (band, cnt, profit, margin, loss_pct) in enumerate(rows):
        cx = pl + i * slot + slot / 2
        x = cx - bw / 2
        color = GREEN if profit >= 0 else RED
        dark = GREEN_DARK if profit >= 0 else RED_DARK
        y = y_pos(profit) if profit >= 0 else zero_y
        bh = abs(y_pos(profit) - zero_y)

        lines.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{max(bh, 3):.1f}" rx="6" fill="{color}"/>')

        val_txt = f"+${profit/1000:,.1f}K" if profit >= 0 else f"-${abs(profit)/1000:,.1f}K"
        if profit >= 0:
            lines.append(f'  <text x="{cx:.1f}" y="{y - 22:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{dark}">{val_txt}</text>')
            lines.append(f'  <text x="{cx:.1f}" y="{y - 7:.1f}" text-anchor="middle" font-size="10.5" fill="{TEXT_MUTED}">{margin:+.1f}% margin | {loss_pct:.0f}% loss</text>')
        else:
            lines.append(f'  <text x="{cx:.1f}" y="{y + bh + 18:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="{dark}">{val_txt}</text>')
            lines.append(f'  <text x="{cx:.1f}" y="{y + bh + 33:.1f}" text-anchor="middle" font-size="10.5" fill="{TEXT_MUTED}">{margin:+.1f}% margin | {loss_pct:.0f}% loss</text>')

        lines.append(f'  <text x="{cx:.1f}" y="{h - pb + 24}" text-anchor="middle" font-size="12" font-weight="600" fill="{TEXT_DARK}">{esc(band)}</text>')
        lines.append(f'  <text x="{cx:.1f}" y="{h - pb + 40}" text-anchor="middle" font-size="10.5" fill="{TEXT_MUTED}">n = {cnt:,} rows</text>')

    lines.extend(svg_footer())
    save_svg(IMG_DIR / "02_discount_cliff.svg", lines, h)


def chart_subcategory_profit(conn: sqlite3.Connection) -> None:
    rows = conn.execute(
        """
        SELECT sub_category, ROUND(SUM(profit), 2), ROUND((SUM(profit) / SUM(sales)) * 100.0, 1)
        FROM orders
        GROUP BY sub_category
        ORDER BY SUM(profit) DESC
        """
    ).fetchall()

    w, h = 980, 560
    pl, pr, pt, pb = 140, 120, 92, 52
    cw, ch = w - pl - pr, h - pt - pb

    min_v, max_v = -40000.0, 76000.0
    v_range = max_v - min_v
    def x_pos(v: float) -> float:
        return pl + (v - min_v) / v_range * cw

    zero_x = x_pos(0)
    lines = svg_header(
        w,
        h,
        "Profitability by Sub-Category (All 17 Sub-Categories)",
        "Copiers lead at +$55.6K (37.2% margin), while Tables (-$17.7K), Bookcases (-$3.5K) & Supplies (-$1.2K) lose money",
    )

    for tick in [-20000, 0, 20000, 40000, 60000]:
        x = x_pos(tick)
        stroke = "#64748b" if tick == 0 else GRID
        sw = "1.4" if tick == 0 else "1"
        lines.append(f'  <line x1="{x:.1f}" y1="{pt}" x2="{x:.1f}" y2="{h - pb}" stroke="{stroke}" stroke-width="{sw}"/>')
        lbl = "$0" if tick == 0 else (f"+${tick//1000}K" if tick > 0 else f"-${abs(tick)//1000}K")
        lines.append(f'  <text x="{x:.1f}" y="{h - pb + 18}" text-anchor="middle" font-size="11" fill="{TEXT_MUTED}">{lbl}</text>')

    row_h = ch / len(rows)
    bh = row_h * 0.64
    for i, (sub, profit, margin) in enumerate(rows):
        cy = pt + i * row_h + row_h / 2
        y = cy - bh / 2
        color = GREEN if profit >= 0 else RED
        dark = GREEN_DARK if profit >= 0 else RED_DARK
        x = zero_x if profit >= 0 else x_pos(profit)
        bw = abs(x_pos(profit) - zero_x)

        lines.append(f'  <text x="{pl - 12}" y="{cy + 4:.1f}" text-anchor="end" font-size="12" font-weight="600" fill="{TEXT_DARK}">{esc(sub)}</text>')
        lines.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{max(bw, 2):.1f}" height="{bh:.1f}" rx="4" fill="{color}"/>')

        lbl = f"+${profit/1000:.1f}K ({margin:+.1f}%)" if profit >= 0 else f"-${abs(profit)/1000:.1f}K ({margin:+.1f}%)"
        if profit >= 0:
            lines.append(f'  <text x="{x + bw + 8:.1f}" y="{cy + 4:.1f}" font-size="11" font-weight="600" fill="{dark}">{lbl}</text>')
        else:
            lines.append(f'  <text x="{x - 8:.1f}" y="{cy + 4:.1f}" text-anchor="end" font-size="11" font-weight="600" fill="{dark}">{lbl}</text>')

    lines.extend(svg_footer())
    save_svg(IMG_DIR / "03_subcategory_profitability.svg", lines, h)


def chart_region_heatmap(conn: sqlite3.Connection) -> None:
    regions = ["West", "East", "South", "Central"]
    subcats = [r[0] for r in conn.execute("SELECT sub_category FROM orders GROUP BY sub_category ORDER BY SUM(profit) DESC").fetchall()]
    data = {
        (reg, sub): val
        for reg, sub, val in conn.execute(
            "SELECT region, sub_category, ROUND(SUM(profit), 0) FROM orders GROUP BY region, sub_category"
        ).fetchall()
    }

    w, h = 840, 620
    pl, pr, pt, pb = 148, 36, 118, 52
    cw, ch = w - pl - pr, h - pt - pb
    cell_w = cw / len(regions)
    cell_h = ch / len(subcats)

    max_pos = 20000.0
    max_neg = 11500.0

    lines = svg_header(
        w,
        h,
        "Profit Heatmap: Region × Sub-Category (USD)",
        "Red cells expose discount-driven losses — East × Tables (-$11.0K) is the #1 recovery target",
    )

    for j, reg in enumerate(regions):
        cx = pl + j * cell_w + cell_w / 2
        lines.append(f'  <text x="{cx:.1f}" y="{pt - 12}" text-anchor="middle" font-size="13" font-weight="700" fill="{TEXT_DARK}">{reg}</text>')

    for i, sub in enumerate(subcats):
        cy = pt + i * cell_h + cell_h / 2
        lines.append(f'  <text x="{pl - 12}" y="{cy + 4:.1f}" text-anchor="end" font-size="11.5" font-weight="600" fill="{TEXT_DARK}">{esc(sub)}</text>')
        for j, reg in enumerate(regions):
            val = data.get((reg, sub), 0.0)
            x = pl + j * cell_w + 2
            y = pt + i * cell_h + 2
            if val >= 0:
                t = min(val / max_pos, 1.0)
                fill = lerp_hex((241, 245, 249), (16, 185, 129), t ** 0.7)
                txt_col = "#ffffff" if t > 0.58 else TEXT_DARK
            else:
                t = min(abs(val) / max_neg, 1.0)
                fill = lerp_hex((254, 242, 242), (220, 38, 38), t ** 0.65)
                txt_col = "#ffffff" if t > 0.45 else RED_DARK

            lines.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{cell_w - 4:.1f}" height="{cell_h - 4:.1f}" rx="4" fill="{fill}"/>')
            disp = f"+${val/1000:.1f}K" if val >= 0 else f"-${abs(val)/1000:.1f}K"
            lines.append(f'  <text x="{x + (cell_w - 4)/2:.1f}" y="{cy + 4:.1f}" text-anchor="middle" font-size="10.5" font-weight="600" fill="{txt_col}">{disp}</text>')

    lines.extend(svg_footer())
    save_svg(IMG_DIR / "04_region_subcategory_heatmap.svg", lines, h)


def chart_top_bottom_states(conn: sqlite3.Connection) -> None:
    top_rows = conn.execute(
        """
        SELECT state, ROUND(SUM(profit), 2), ROUND(AVG(discount)*100.0, 1)
        FROM orders GROUP BY state ORDER BY SUM(profit) DESC LIMIT 8
        """
    ).fetchall()
    bot_rows = conn.execute(
        """
        SELECT state, ROUND(SUM(profit), 2), ROUND(AVG(discount)*100.0, 1)
        FROM orders GROUP BY state ORDER BY SUM(profit) ASC LIMIT 8
        """
    ).fetchall()
    rows = top_rows + list(reversed(bot_rows))

    w, h = 1020, 560
    pl, pr, pt, pb = 148, 120, 94, 52
    cw, ch = w - pl - pr, h - pt - pb
    min_v, max_v = -64000.0, 108000.0
    v_range = max_v - min_v
    def x_pos(v: float) -> float:
        return pl + (v - min_v) / v_range * cw

    zero_x = x_pos(0)
    lines = svg_header(
        w,
        h,
        "Top 8 Profitable vs Bottom 8 Loss-Making States",
        "Profitable leaders average 0–7% discounts, while bottom states all suffer from 29–39% average discounting",
    )

    for tick in [-30000, -15000, 0, 25000, 50000, 75000]:
        x = x_pos(tick)
        stroke = "#64748b" if tick == 0 else GRID
        sw = "1.4" if tick == 0 else "1"
        lines.append(f'  <line x1="{x:.1f}" y1="{pt}" x2="{x:.1f}" y2="{h - pb}" stroke="{stroke}" stroke-width="{sw}"/>')
        lbl = "$0" if tick == 0 else (f"+${tick//1000}K" if tick > 0 else f"-${abs(tick)//1000}K")
        lines.append(f'  <text x="{x:.1f}" y="{h - pb + 18}" text-anchor="middle" font-size="11" fill="{TEXT_MUTED}">{lbl}</text>')

    # Divider between top 8 and bottom 8
    div_y = pt + ch / 2
    lines.append(f'  <line x1="{pl}" y1="{div_y:.1f}" x2="{w - pr}" y2="{div_y:.1f}" stroke="#cbd5e1" stroke-dasharray="4 4" stroke-width="1.2"/>')

    row_h = ch / len(rows)
    bh = row_h * 0.62
    for i, (state, profit, avg_disc) in enumerate(rows):
        cy = pt + i * row_h + row_h / 2
        y = cy - bh / 2
        color = GREEN if profit >= 0 else RED
        dark = GREEN_DARK if profit >= 0 else RED_DARK
        x = zero_x if profit >= 0 else x_pos(profit)
        bw = abs(x_pos(profit) - zero_x)

        lines.append(f'  <text x="{pl - 12}" y="{cy + 4:.1f}" text-anchor="end" font-size="12" font-weight="600" fill="{TEXT_DARK}">{esc(state)}</text>')
        lines.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{max(bw, 2):.1f}" height="{bh:.1f}" rx="4" fill="{color}"/>')

        lbl = f"+${profit/1000:.1f}K (avg disc {avg_disc:.1f}%)" if profit >= 0 else f"-${abs(profit)/1000:.1f}K (avg disc {avg_disc:.1f}%)"
        if profit >= 0:
            lines.append(f'  <text x="{x + bw + 8:.1f}" y="{cy + 4:.1f}" font-size="10.8" font-weight="600" fill="{dark}">{lbl}</text>')
        else:
            lines.append(f'  <text x="{x - 8:.1f}" y="{cy + 4:.1f}" text-anchor="end" font-size="10.8" font-weight="600" fill="{dark}">{lbl}</text>')

    lines.extend(svg_footer())
    save_svg(IMG_DIR / "05_top_bottom_states.svg", lines, h)


def main() -> None:
    assert DB_PATH.exists(), f"Missing DB: {DB_PATH}. Run scripts/load_to_sqlite.py first."
    IMG_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    try:
        chart_monthly_trend(conn)
        chart_discount_cliff(conn)
        chart_subcategory_profit(conn)
        chart_region_heatmap(conn)
        chart_top_bottom_states(conn)
    finally:
        conn.close()
    print("=== Day 5 EDA Charts Generation Complete ===")


if __name__ == "__main__":
    main()
