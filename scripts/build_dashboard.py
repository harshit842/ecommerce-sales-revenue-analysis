"""Day 6: Build a Self-Contained Interactive 2-Page Executive HTML Dashboard.

Queries aggregated cubes directly from data/superstore.db and embeds them as
compact JSON into dashboard/superstore_interactive_dashboard.html.
Zero external CDN dependencies — works completely offline in any browser and
can be hosted directly via GitHub Pages.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "superstore.db"
OUT_HTML = ROOT / "dashboard" / "superstore_interactive_dashboard.html"


def build_data_payload(conn: sqlite3.Connection) -> dict:
    # Fact cube for KPIs, discount bands, categories, sub-categories, regions
    fact_rows = conn.execute(
        """
        SELECT
            order_year, region, category, sub_category, segment, discount_band,
            COUNT(*) AS rows,
            SUM(quantity) AS qty,
            ROUND(SUM(sales), 2) AS sales,
            ROUND(SUM(profit), 2) AS profit,
            SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) AS loss_rows,
            SUM(shipping_days) AS ship_days_sum
        FROM orders
        GROUP BY order_year, region, category, sub_category, segment, discount_band
        """
    ).fetchall()

    # Monthly cube for time-series chart
    monthly_rows = conn.execute(
        """
        SELECT
            order_year, order_month, region, category, segment,
            ROUND(SUM(sales), 2) AS sales,
            ROUND(SUM(profit), 2) AS profit
        FROM orders
        GROUP BY order_year, order_month, region, category, segment
        """
    ).fetchall()

    # State cube for top/bottom states table
    state_rows = conn.execute(
        """
        SELECT
            order_year, region, category, segment, state,
            COUNT(*) AS rows,
            ROUND(SUM(sales), 2) AS sales,
            ROUND(SUM(profit), 2) AS profit,
            ROUND(SUM(discount), 4) AS disc_sum
        FROM orders
        GROUP BY order_year, region, category, segment, state
        """
    ).fetchall()

    # Shipping mode cube
    ship_rows = conn.execute(
        """
        SELECT
            order_year, region, category, segment, ship_mode,
            COUNT(*) AS rows,
            SUM(shipping_days) AS ship_days_sum,
            ROUND(SUM(sales), 2) AS sales,
            ROUND(SUM(profit), 2) AS profit
        FROM orders
        GROUP BY order_year, region, category, segment, ship_mode
        """
    ).fetchall()

    # Distinct order count lookup (exact per full filter combo is approximated
    # cleanly via exact unique-orders cube on the 4 slicer dimensions)
    order_count_rows = conn.execute(
        """
        SELECT order_year, region, category, segment, COUNT(DISTINCT order_id)
        FROM orders
        GROUP BY order_year, region, category, segment
        """
    ).fetchall()

    # Global top 10 loss-making products (reference table on Page 2)
    loss_products = conn.execute(
        """
        SELECT
            product_name, sub_category, region, category,
            SUM(quantity) AS qty,
            ROUND(SUM(sales), 2) AS sales,
            ROUND(SUM(profit), 2) AS profit,
            ROUND(AVG(discount) * 100.0, 1) AS avg_disc
        FROM orders
        GROUP BY product_name, sub_category, region, category
        HAVING SUM(profit) < -200
        ORDER BY profit ASC
        LIMIT 25
        """
    ).fetchall()

    return {
        "fact": fact_rows,
        "monthly": monthly_rows,
        "state": state_rows,
        "ship": ship_rows,
        "orders": order_count_rows,
        "lossProducts": loss_products,
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>E-Commerce Sales & Revenue Dashboard | Sample Superstore</title>
<style>
  :root {
    --bg: #f8fafc;
    --card: #ffffff;
    --border: #e2e8f0;
    --text: #0f172a;
    --muted: #64748b;
    --blue: #2563eb;
    --blue-soft: #eff6ff;
    --green: #10b981;
    --green-dark: #047857;
    --red: #ef4444;
    --red-dark: #b91c1c;
    --amber: #f59e0b;
    --shadow: 0 1px 3px rgba(15, 23, 42, 0.06), 0 1px 2px rgba(15, 23, 42, 0.04);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.45;
  }
  header {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 100%);
    color: #fff;
    padding: 22px 28px;
    border-bottom: 1px solid rgba(255,255,255,0.1);
  }
  .header-inner {
    max-width: 1320px;
    margin: 0 auto;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
  }
  header h1 { font-size: 22px; font-weight: 700; letter-spacing: -0.01em; }
  header p { font-size: 13px; color: #cbd5e1; margin-top: 3px; }
  .tabs { display: flex; gap: 8px; }
  .tab-btn {
    padding: 9px 16px;
    border: 1px solid rgba(255,255,255,0.22);
    background: rgba(255,255,255,0.08);
    color: #e2e8f0;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.15s ease;
  }
  .tab-btn:hover { background: rgba(255,255,255,0.18); }
  .tab-btn.active { background: #fff; color: #0f172a; border-color: #fff; }

  .container { max-width: 1320px; margin: 0 auto; padding: 20px 24px 40px; }

  .slicers {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 18px;
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    gap: 14px;
    box-shadow: var(--shadow);
    margin-bottom: 18px;
  }
  .slicer { display: flex; flex-direction: column; gap: 4px; min-width: 150px; flex: 1; }
  .slicer label { font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--muted); letter-spacing: 0.04em; }
  .slicer select {
    padding: 8px 10px;
    border: 1px solid var(--border);
    border-radius: 8px;
    font-size: 13px;
    color: var(--text);
    background: #fff;
    cursor: pointer;
  }
  .reset-btn {
    padding: 8px 14px;
    border: 1px solid var(--border);
    background: #f1f5f9;
    color: var(--text);
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
  }
  .reset-btn:hover { background: #e2e8f0; }

  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 14px;
    margin-bottom: 18px;
  }
  .kpi {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px 18px;
    box-shadow: var(--shadow);
  }
  .kpi .label { font-size: 11.5px; font-weight: 600; color: var(--muted); text-transform: uppercase; letter-spacing: 0.03em; }
  .kpi .value { font-size: 26px; font-weight: 700; margin-top: 6px; letter-spacing: -0.02em; }
  .kpi .sub { font-size: 12px; color: var(--muted); margin-top: 4px; }
  .pos { color: var(--green-dark); }
  .neg { color: var(--red-dark); }

  .grid-2 {
    display: grid;
    grid-template-columns: repeat(12, 1fr);
    gap: 16px;
    margin-bottom: 16px;
  }
  .col-8 { grid-column: span 8; }
  .col-6 { grid-column: span 6; }
  .col-4 { grid-column: span 4; }
  .col-12 { grid-column: span 12; }
  @media (max-width: 980px) {
    .col-8, .col-6, .col-4 { grid-column: span 12; }
  }

  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px 20px;
    box-shadow: var(--shadow);
  }
  .card h2 { font-size: 15px; font-weight: 700; color: var(--text); }
  .card .hint { font-size: 12px; color: var(--muted); margin: 2px 0 14px; }

  .bar-list { display: flex; flex-direction: column; gap: 10px; }
  .bar-row { display: grid; grid-template-columns: 125px 1fr 110px; align-items: center; gap: 10px; font-size: 12.5px; }
  .bar-name { font-weight: 600; color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .bar-track { height: 18px; background: #f1f5f9; border-radius: 6px; position: relative; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 6px; transition: width 0.25s ease; }
  .bar-val { text-align: right; font-weight: 700; font-variant-numeric: tabular-nums; }

  table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
  th {
    text-align: left;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    color: var(--muted);
    padding: 8px 8px;
    border-bottom: 1.5px solid var(--border);
  }
  td { padding: 8px 8px; border-bottom: 1px solid #f1f5f9; }
  th.num, td.num { text-align: right; font-variant-numeric: tabular-nums; }
  tr:last-child td { border-bottom: none; }
  .pill {
    display: inline-block;
    padding: 2px 7px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
  }
  .pill-green { background: #dcfce7; color: #166534; }
  .pill-red { background: #fee2e2; color: #991b1b; }
  .pill-amber { background: #fef3c7; color: #92400e; }

  .hidden { display: none; }
  footer {
    text-align: center;
    font-size: 12px;
    color: var(--muted);
    margin-top: 24px;
  }
  footer a { color: var(--blue); text-decoration: none; font-weight: 600; }
  svg { width: 100%; height: auto; display: block; }
  .insight-banner {
    background: var(--blue-soft);
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 13px;
    color: #1e3a8a;
    margin-bottom: 18px;
  }
</style>
</head>
<body>
<header>
  <div class="header-inner">
    <div>
      <h1>E-Commerce Sales &amp; Revenue Dashboard</h1>
      <p>Sample Superstore (2014–2017) &bull; 9,993 Cleaned Rows &bull; Interactive 2-Page Executive Report</p>
    </div>
    <div class="tabs">
      <button class="tab-btn active" data-tab="overview">Page 1: Executive Overview</button>
      <button class="tab-btn" data-tab="profit">Page 2: Profitability &amp; Discounts</button>
    </div>
  </div>
</header>

<div class="container">
  <div class="slicers">
    <div class="slicer">
      <label for="fYear">Order Year</label>
      <select id="fYear">
        <option value="ALL">All Years (2014–2017)</option>
        <option value="2014">2014</option>
        <option value="2015">2015</option>
        <option value="2016">2016</option>
        <option value="2017">2017</option>
      </select>
    </div>
    <div class="slicer">
      <label for="fRegion">Region</label>
      <select id="fRegion">
        <option value="ALL">All Regions</option>
        <option value="West">West</option>
        <option value="East">East</option>
        <option value="South">South</option>
        <option value="Central">Central</option>
      </select>
    </div>
    <div class="slicer">
      <label for="fCategory">Category</label>
      <select id="fCategory">
        <option value="ALL">All Categories</option>
        <option value="Technology">Technology</option>
        <option value="Office Supplies">Office Supplies</option>
        <option value="Furniture">Furniture</option>
      </select>
    </div>
    <div class="slicer">
      <label for="fSegment">Customer Segment</label>
      <select id="fSegment">
        <option value="ALL">All Segments</option>
        <option value="Consumer">Consumer</option>
        <option value="Corporate">Corporate</option>
        <option value="Home Office">Home Office</option>
      </select>
    </div>
    <button class="reset-btn" id="resetBtn">Reset Filters</button>
  </div>

  <!-- PAGE 1 -->
  <section id="page-overview">
    <div class="insight-banner" id="insightBanner"></div>
    <div class="kpi-grid" id="kpiGrid"></div>

    <div class="grid-2">
      <div class="card col-8">
        <h2>Monthly Sales vs Profit Trend</h2>
        <div class="hint">Filtered monthly performance — Q4 (Oct–Dec) consistently drives peak revenue</div>
        <div id="monthlyChart"></div>
      </div>
      <div class="card col-4">
        <h2>Category Sales &amp; Margin</h2>
        <div class="hint">Sales contribution with net profit margin %</div>
        <div id="categoryBars" class="bar-list"></div>
      </div>
    </div>

    <div class="grid-2">
      <div class="card col-6">
        <h2>Regional Profit Breakdown</h2>
        <div class="hint">Net profit (USD) and profit margin across the 4 US regions</div>
        <div id="regionTable"></div>
      </div>
      <div class="card col-6">
        <h2>Shipping Mode Performance</h2>
        <div class="hint">Share of line items, average delivery delay, and profit margin</div>
        <div id="shipTable"></div>
      </div>
    </div>
  </section>

  <!-- PAGE 2 -->
  <section id="page-profit" class="hidden">
    <div class="grid-2">
      <div class="card col-6">
        <h2>The Discount Cliff: Profit by Discount Band</h2>
        <div class="hint">Total profit flips strongly negative above 20% discount</div>
        <div id="discountChart"></div>
      </div>
      <div class="card col-6">
        <h2>Sub-Category Profitability</h2>
        <div class="hint">Net profit sorted from highest earner to biggest loss-maker</div>
        <div id="subcatBars" class="bar-list"></div>
      </div>
    </div>

    <div class="grid-2">
      <div class="card col-6">
        <h2>Top 8 Profitable vs Bottom 8 Loss States</h2>
        <div class="hint">Notice the stark gap in average discount rates</div>
        <div id="statesTable"></div>
      </div>
      <div class="card col-6">
        <h2>Priority Loss-Making Products</h2>
        <div class="hint">Highest net losses filtered by selected Region &amp; Category</div>
        <div id="lossProductsTable"></div>
      </div>
    </div>
  </section>

  <footer>
    *Order count sums distinct orders per selected Year/Region/Category/Segment bucket. &bull;
    Built from <code>data/superstore.db</code> via <code>scripts/build_dashboard.py</code> &bull;
    View full SQL, Python EDA &amp; Power BI DAX on
    <a href="https://github.com/harshit842/ecommerce-sales-revenue-analysis" target="_blank" rel="noopener">GitHub</a>
  </footer>
</div>

<script>
const DATA = __DATA_PAYLOAD__;
const BAND_ORDER = ["0% (No Discount)", "1-10%", "11-20%", "21-40%", ">40%"];
const MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];

const fmtMoney = v => {
  const neg = v < 0;
  const abs = Math.abs(v);
  if (abs >= 1e6) return (neg ? "-$" : "$") + (abs / 1e6).toFixed(2) + "M";
  if (abs >= 1e3) return (neg ? "-$" : "$") + (abs / 1e3).toFixed(1) + "K";
  return (neg ? "-$" : "$") + abs.toFixed(0);
};
const fmtExact = v => (v < 0 ? "-$" : "$") + Math.abs(v).toLocaleString("en-US", { maximumFractionDigits: 0 });
const fmtPct = v => (v >= 0 ? "" : "") + v.toFixed(1) + "%";

function getFilters() {
  return {
    year: document.getElementById("fYear").value,
    region: document.getElementById("fRegion").value,
    category: document.getElementById("fCategory").value,
    segment: document.getElementById("fSegment").value,
  };
}

function match(row, f) {
  if (f.year !== "ALL" && String(row[0]) !== f.year) return false;
  return true;
}

function render() {
  const f = getFilters();
  const facts = DATA.fact.filter(r =>
    (f.year === "ALL" || String(r[0]) === f.year) &&
    (f.region === "ALL" || r[1] === f.region) &&
    (f.category === "ALL" || r[2] === f.category) &&
    (f.segment === "ALL" || r[4] === f.segment)
  );

  let rows = 0, qty = 0, sales = 0, profit = 0, lossRows = 0, shipSum = 0;
  for (const r of facts) {
    rows += r[6]; qty += r[7]; sales += r[8]; profit += r[9]; lossRows += r[10]; shipSum += r[11];
  }
  const margin = sales > 0 ? (profit / sales) * 100 : 0;
  const lossPct = rows > 0 ? (lossRows / rows) * 100 : 0;
  const avgShip = rows > 0 ? shipSum / rows : 0;

  let orderEst = 0;
  for (const r of DATA.orders) {
    if ((f.year === "ALL" || String(r[0]) === f.year) &&
        (f.region === "ALL" || r[1] === f.region) &&
        (f.category === "ALL" || r[2] === f.category) &&
        (f.segment === "ALL" || r[3] === f.segment)) {
      orderEst += r[4];
    }
  }
  const aov = orderEst > 0 ? sales / orderEst : 0;

  document.getElementById("insightBanner").innerHTML =
    `<strong>Active Selection Summary:</strong> ${rows.toLocaleString()} line items generating ` +
    `<strong>${fmtExact(sales)}</strong> in sales and <strong class="${profit >= 0 ? 'pos' : 'neg'}">${fmtExact(profit)}</strong> ` +
    `in profit (<strong>${fmtPct(margin)}</strong> margin). ` +
    `<strong>${fmtPct(lossPct)}</strong> of filtered line items are loss-making.`;

  const kpis = [
    { label: "Total Sales", value: fmtMoney(sales), sub: fmtExact(sales), cls: "" },
    { label: "Total Profit", value: fmtMoney(profit), sub: fmtExact(profit), cls: profit >= 0 ? "pos" : "neg" },
    { label: "Profit Margin", value: fmtPct(margin), sub: "Net profit / Sales", cls: margin >= 0 ? "pos" : "neg" },
    { label: "Units Sold", value: qty.toLocaleString(), sub: `${rows.toLocaleString()} line items`, cls: "" },
    { label: "Avg Sale / Order*", value: fmtExact(aov), sub: `${orderEst.toLocaleString()} category-orders`, cls: "" },
    { label: "Loss-Making Rows", value: fmtPct(lossPct), sub: `Avg ship: ${avgShip.toFixed(2)} days`, cls: lossPct > 20 ? "neg" : "" },
  ];
  document.getElementById("kpiGrid").innerHTML = kpis.map(k =>
    `<div class="kpi"><div class="label">${k.label}</div><div class="value ${k.cls}">${k.value}</div><div class="sub">${k.sub}</div></div>`
  ).join("");

  renderMonthly(f);
  renderCategoryBars(facts);
  renderRegionTable(facts);
  renderShipTable(f);
  renderDiscountChart(facts);
  renderSubcatBars(facts);
  renderStatesTable(f);
  renderLossProducts(f);
}

function renderMonthly(f) {
  const buckets = new Map();
  for (const r of DATA.monthly) {
    if ((f.year !== "ALL" && String(r[0]) !== f.year) ||
        (f.region !== "ALL" && r[2] !== f.region) ||
        (f.category !== "ALL" && r[3] !== f.category) ||
        (f.segment !== "ALL" && r[4] !== f.segment)) continue;
    const key = f.year === "ALL" ? String(r[1]).padStart(2, "0") : `${r[0]}-${String(r[1]).padStart(2, "0")}`;
    const cur = buckets.get(key) || { sales: 0, profit: 0, label: MONTHS[r[1] - 1] };
    cur.sales += r[5]; cur.profit += r[6];
    buckets.set(key, cur);
  }
  const arr = [...buckets.entries()].sort((a, b) => a[0].localeCompare(b[0])).map(e => e[1]);
  if (!arr.length) { document.getElementById("monthlyChart").innerHTML = "<p>No data</p>"; return; }

  const W = 720, H = 260, pl = 56, pr = 20, pt = 20, pb = 34;
  const cw = W - pl - pr, ch = H - pt - pb;
  const maxV = Math.max(...arr.map(d => d.sales), 1000) * 1.12;
  const minV = Math.min(...arr.map(d => d.profit), 0) * 1.15;
  const span = maxV - minV || 1;
  const x = i => pl + (arr.length === 1 ? cw / 2 : (i / (arr.length - 1)) * cw);
  const y = v => pt + (maxV - v) / span * ch;

  let svg = `<svg viewBox="0 0 ${W} ${H}">`;
  for (let i = 0; i <= 4; i++) {
    const val = minV + (span * i / 4);
    const yy = y(val);
    svg += `<line x1="${pl}" y1="${yy}" x2="${W - pr}" y2="${yy}" stroke="${Math.abs(val) < 1 ? '#94a3b8' : '#e2e8f0'}" />`;
    svg += `<text x="${pl - 8}" y="${yy + 4}" text-anchor="end" font-size="11" fill="#64748b">${fmtMoney(val)}</text>`;
  }
  const sPts = arr.map((d, i) => `${x(i)},${y(d.sales)}`).join(" ");
  const pPts = arr.map((d, i) => `${x(i)},${y(d.profit)}`).join(" ");
  svg += `<polyline fill="none" stroke="#2563eb" stroke-width="2.6" points="${sPts}" />`;
  svg += `<polyline fill="none" stroke="#10b981" stroke-width="2.4" points="${pPts}" />`;
  arr.forEach((d, i) => {
    svg += `<circle cx="${x(i)}" cy="${y(d.sales)}" r="3.5" fill="#2563eb"><title>${d.label}: Sales ${fmtExact(d.sales)}</title></circle>`;
    svg += `<circle cx="${x(i)}" cy="${y(d.profit)}" r="3.5" fill="${d.profit >= 0 ? '#10b981' : '#ef4444'}"><title>${d.label}: Profit ${fmtExact(d.profit)}</title></circle>`;
    svg += `<text x="${x(i)}" y="${H - 12}" text-anchor="middle" font-size="11" fill="#64748b">${d.label}</text>`;
  });
  svg += `<rect x="${W - 180}" y="4" width="12" height="4" rx="2" fill="#2563eb"/><text x="${W - 164}" y="10" font-size="11" fill="#0f172a">Sales</text>`;
  svg += `<rect x="${W - 110}" y="4" width="12" height="4" rx="2" fill="#10b981"/><text x="${W - 94}" y="10" font-size="11" fill="#0f172a">Profit</text>`;
  svg += `</svg>`;
  document.getElementById("monthlyChart").innerHTML = svg;
}

function renderCategoryBars(facts) {
  const map = new Map();
  for (const r of facts) {
    const cur = map.get(r[2]) || { sales: 0, profit: 0 };
    cur.sales += r[8]; cur.profit += r[9];
    map.set(r[2], cur);
  }
  const arr = [...map.entries()].sort((a, b) => b[1].sales - a[1].sales);
  const maxS = Math.max(...arr.map(x => x[1].sales), 1);
  document.getElementById("categoryBars").innerHTML = arr.map(([name, d]) => {
    const m = d.sales > 0 ? (d.profit / d.sales * 100) : 0;
    const pctW = (d.sales / maxS * 100).toFixed(1);
    const pillCls = m >= 12 ? "pill-green" : (m >= 0 ? "pill-amber" : "pill-red");
    return `
      <div>
        <div style="display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:4px;">
          <strong>${name}</strong>
          <span>${fmtMoney(d.sales)} &nbsp;<span class="pill ${pillCls}">${fmtPct(m)}</span></span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:${pctW}%;background:#2563eb;"></div></div>
      </div>`;
  }).join("") || "<p>No data</p>";
}

function renderRegionTable(facts) {
  const map = new Map();
  for (const r of facts) {
    const cur = map.get(r[1]) || { rows: 0, sales: 0, profit: 0, loss: 0 };
    cur.rows += r[6]; cur.sales += r[8]; cur.profit += r[9]; cur.loss += r[10];
    map.set(r[1], cur);
  }
  const arr = [...map.entries()].sort((a, b) => b[1].profit - a[1].profit);
  const body = arr.map(([reg, d]) => {
    const m = d.sales > 0 ? d.profit / d.sales * 100 : 0;
    const l = d.rows > 0 ? d.loss / d.rows * 100 : 0;
    return `<tr>
      <td><strong>${reg}</strong></td>
      <td class="num">${fmtExact(d.sales)}</td>
      <td class="num ${d.profit >= 0 ? 'pos' : 'neg'}"><strong>${fmtExact(d.profit)}</strong></td>
      <td class="num">${fmtPct(m)}</td>
      <td class="num">${fmtPct(l)}</td>
    </tr>`;
  }).join("");
  document.getElementById("regionTable").innerHTML =
    `<table><thead><tr><th>Region</th><th class="num">Sales</th><th class="num">Profit</th><th class="num">Margin</th><th class="num">Loss %</th></tr></thead><tbody>${body}</tbody></table>`;
}

function renderShipTable(f) {
  const map = new Map();
  for (const r of DATA.ship) {
    if ((f.year !== "ALL" && String(r[0]) !== f.year) ||
        (f.region !== "ALL" && r[1] !== f.region) ||
        (f.category !== "ALL" && r[2] !== f.category) ||
        (f.segment !== "ALL" && r[3] !== f.segment)) continue;
    const cur = map.get(r[4]) || { rows: 0, days: 0, sales: 0, profit: 0 };
    cur.rows += r[5]; cur.days += r[6]; cur.sales += r[7]; cur.profit += r[8];
    map.set(r[4], cur);
  }
  const arr = [...map.entries()].sort((a, b) => b[1].rows - a[1].rows);
  const totRows = arr.reduce((s, x) => s + x[1].rows, 0) || 1;
  const body = arr.map(([mode, d]) => {
    const m = d.sales > 0 ? d.profit / d.sales * 100 : 0;
    return `<tr>
      <td><strong>${mode}</strong></td>
      <td class="num">${fmtPct(d.rows / totRows * 100)}</td>
      <td class="num">${(d.days / d.rows).toFixed(2)} d</td>
      <td class="num">${fmtExact(d.sales)}</td>
      <td class="num ${m >= 12 ? 'pos' : ''}">${fmtPct(m)}</td>
    </tr>`;
  }).join("");
  document.getElementById("shipTable").innerHTML =
    `<table><thead><tr><th>Ship Mode</th><th class="num">Share</th><th class="num">Avg Days</th><th class="num">Sales</th><th class="num">Margin</th></tr></thead><tbody>${body}</tbody></table>`;
}

function renderDiscountChart(facts) {
  const map = new Map();
  for (const b of BAND_ORDER) map.set(b, { sales: 0, profit: 0, rows: 0, loss: 0 });
  for (const r of facts) {
    const cur = map.get(r[5]);
    if (!cur) continue;
    cur.rows += r[6]; cur.sales += r[8]; cur.profit += r[9]; cur.loss += r[10];
  }
  const arr = BAND_ORDER.map(b => [b, map.get(b)]);
  const maxAbs = Math.max(...arr.map(x => Math.abs(x[1].profit)), 1);
  const W = 560, H = 290, pl = 62, pr = 16, pt = 28, pb = 48;
  const cw = W - pl - pr, ch = H - pt - pb;
  const maxV = Math.max(...arr.map(x => x[1].profit), 1000) * 1.2;
  const minV = Math.min(...arr.map(x => x[1].profit), -1000) * 1.25;
  const span = maxV - minV || 1;
  const y = v => pt + (maxV - v) / span * ch;
  const zY = y(0);
  const slot = cw / arr.length;
  const bw = slot * 0.56;

  let svg = `<svg viewBox="0 0 ${W} ${H}">`;
  svg += `<line x1="${pl}" y1="${zY}" x2="${W - pr}" y2="${zY}" stroke="#64748b" stroke-width="1.3"/>`;
  arr.forEach(([band, d], i) => {
    const cx = pl + i * slot + slot / 2;
    const yy = d.profit >= 0 ? y(d.profit) : zY;
    const bh = Math.max(Math.abs(y(d.profit) - zY), 2);
    const col = d.profit >= 0 ? "#10b981" : "#ef4444";
    const lbl = fmtMoney(d.profit);
    svg += `<rect x="${cx - bw / 2}" y="${yy}" width="${bw}" height="${bh}" rx="5" fill="${col}"><title>${band}: ${fmtExact(d.profit)}</title></rect>`;
    const ty = d.profit >= 0 ? yy - 6 : yy + bh + 14;
    svg += `<text x="${cx}" y="${ty}" text-anchor="middle" font-size="11" font-weight="700" fill="${d.profit >= 0 ? '#047857' : '#b91c1c'}">${lbl}</text>`;
    const shortLbl = band === "0% (No Discount)" ? "0%" : band;
    svg += `<text x="${cx}" y="${H - 22}" text-anchor="middle" font-size="11.5" font-weight="600" fill="#0f172a">${shortLbl}</text>`;
    const lp = d.rows > 0 ? Math.round(d.loss / d.rows * 100) + "% loss" : "—";
    svg += `<text x="${cx}" y="${H - 8}" text-anchor="middle" font-size="9.5" fill="#64748b">${lp}</text>`;
  });
  svg += `</svg>`;
  document.getElementById("discountChart").innerHTML = svg;
}

function renderSubcatBars(facts) {
  const map = new Map();
  for (const r of facts) {
    const cur = map.get(r[3]) || { profit: 0, sales: 0 };
    cur.profit += r[9]; cur.sales += r[8];
    map.set(r[3], cur);
  }
  const arr = [...map.entries()].sort((a, b) => b[1].profit - a[1].profit);
  const maxAbs = Math.max(...arr.map(x => Math.abs(x[1].profit)), 1);
  document.getElementById("subcatBars").innerHTML = arr.map(([name, d]) => {
    const wPct = (Math.abs(d.profit) / maxAbs * 100).toFixed(1);
    const col = d.profit >= 0 ? "#10b981" : "#ef4444";
    const cls = d.profit >= 0 ? "pos" : "neg";
    return `<div class="bar-row">
      <div class="bar-name">${name}</div>
      <div class="bar-track"><div class="bar-fill" style="width:${wPct}%;background:${col};"></div></div>
      <div class="bar-val ${cls}">${fmtMoney(d.profit)}</div>
    </div>`;
  }).join("") || "<p>No data</p>";
}

function renderStatesTable(f) {
  const map = new Map();
  for (const r of DATA.state) {
    if ((f.year !== "ALL" && String(r[0]) !== f.year) ||
        (f.region !== "ALL" && r[1] !== f.region) ||
        (f.category !== "ALL" && r[2] !== f.category) ||
        (f.segment !== "ALL" && r[3] !== f.segment)) continue;
    const cur = map.get(r[4]) || { rows: 0, sales: 0, profit: 0, disc: 0 };
    cur.rows += r[5]; cur.sales += r[6]; cur.profit += r[7]; cur.disc += r[8];
    map.set(r[4], cur);
  }
  const arr = [...map.entries()].sort((a, b) => b[1].profit - a[1].profit);
  const show = arr.length > 16 ? [...arr.slice(0, 8), ...arr.slice(-8)] : arr;
  const body = show.map(([st, d]) => {
    const avgD = d.rows > 0 ? (d.disc / d.rows * 100) : 0;
    const badge = avgD >= 25 ? "pill-red" : (avgD >= 12 ? "pill-amber" : "pill-green");
    return `<tr>
      <td><strong>${st}</strong></td>
      <td class="num">${fmtExact(d.sales)}</td>
      <td class="num ${d.profit >= 0 ? 'pos' : 'neg'}"><strong>${fmtExact(d.profit)}</strong></td>
      <td class="num"><span class="pill ${badge}">${avgD.toFixed(1)}%</span></td>
    </tr>`;
  }).join("");
  document.getElementById("statesTable").innerHTML =
    `<table><thead><tr><th>State</th><th class="num">Sales</th><th class="num">Profit</th><th class="num">Avg Disc</th></tr></thead><tbody>${body}</tbody></table>`;
}

function renderLossProducts(f) {
  const filtered = DATA.lossProducts.filter(r =>
    (f.region === "ALL" || r[2] === f.region) &&
    (f.category === "ALL" || r[3] === f.category)
  ).slice(0, 12);
  const body = filtered.map(r => `<tr>
    <td><strong>${r[0].length > 42 ? r[0].slice(0, 42) + "…" : r[0]}</strong><div style="font-size:11px;color:#64748b;">${r[1]} &bull; ${r[2]}</div></td>
    <td class="num neg"><strong>${fmtExact(r[6])}</strong></td>
    <td class="num"><span class="pill pill-red">${r[7]}%</span></td>
  </tr>`).join("") || `<tr><td colspan="3">No major loss-making products match the selected filter.</td></tr>`;
  document.getElementById("lossProductsTable").innerHTML =
    `<table><thead><tr><th>Product</th><th class="num">Profit</th><th class="num">Avg Disc</th></tr></thead><tbody>${body}</tbody></table>`;
}

// Wire events
document.querySelectorAll(".tab-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    const tab = btn.dataset.tab;
    document.getElementById("page-overview").classList.toggle("hidden", tab !== "overview");
    document.getElementById("page-profit").classList.toggle("hidden", tab !== "profit");
  });
});
["fYear", "fRegion", "fCategory", "fSegment"].forEach(id =>
  document.getElementById(id).addEventListener("change", render)
);
document.getElementById("resetBtn").addEventListener("click", () => {
  ["fYear", "fRegion", "fCategory", "fSegment"].forEach(id => document.getElementById(id).value = "ALL");
  render();
});

render();
</script>
</body>
</html>
"""


def main() -> None:
    assert DB_PATH.exists(), f"Missing DB: {DB_PATH}. Run scripts/load_to_sqlite.py first."
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    try:
        payload = build_data_payload(conn)
    finally:
        conn.close()

    json_str = json.dumps(payload, separators=(",", ":"))
    html_out = HTML_TEMPLATE.replace("__DATA_PAYLOAD__", json_str)
    OUT_HTML.write_text(html_out, encoding="utf-8")

    kb = OUT_HTML.stat().st_size / 1024
    print("=== Day 6 Interactive Dashboard Built ===")
    print(f"Output HTML: {OUT_HTML} ({kb:.1f} KB)")
    print(f"Fact cube rows:      {len(payload['fact'])}")
    print(f"Monthly cube rows:   {len(payload['monthly'])}")
    print(f"State cube rows:     {len(payload['state'])}")
    print(f"Ship cube rows:      {len(payload['ship'])}")
    print(f"Loss product alerts: {len(payload['lossProducts'])}")


if __name__ == "__main__":
    main()
