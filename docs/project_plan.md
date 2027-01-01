# 7-Day Execution Plan & Deliverables

A structured roadmap designed to take this project from raw CSV to an interview-ready **Data Analytics portfolio repository**.

---

## Milestones

| Day | Phase | Key Tasks | Deliverable(s) | Status |
|---|---|---|---|---|
| **Day 1** | Setup & Framing | Create repo structure, profile raw dataset, define KPIs & 12 business questions, write environment setup | `README.md`, `docs/data_dictionary.md`, `docs/project_plan.md`, `requirements.txt` | Done |
| **Day 2** | Data Cleaning | Inspect duplicates, `Product ID` vs `Product Name`, date types, `Postal Code` strings; add `Shipping Days`, `Order Year/Month`, `Profit Margin %`, `Discount Band` | `scripts/clean_data.py`, `notebooks/01_data_cleaning.ipynb`, `data/cleaned/superstore_cleaned.csv`, `docs/data_cleaning_report.md` | Done |
| **Day 3** | Core SQL KPIs | Load cleaned CSV into SQLite DB; answer Q1–Q4 (overall KPIs, monthly/yearly trends, shipping delay, category breakdown) | `sql/00_schema.sql`, `scripts/load_to_sqlite.py`, `sql/01_core_kpis.sql`, `scripts/run_sql_report.py`, `docs/sql_core_kpis_results.md` | Done |
| **Day 4** | Advanced SQL | Write CTEs & window functions (`RANK`, `DENSE_RANK`, `NTILE`, running total, Pareto, repeat customers, loss targets) for Q5–Q12 | `sql/02_advanced_analysis.sql`, `scripts/run_sql_report.py`, `docs/sql_advanced_results.md`, `docs/sql_interview_cheatsheet.md` | Done |
| **Day 5** | Python EDA & Visuals | Deep dive on discount vs profit margin, regional heatmaps, top/bottom sub-categories; export clean charts | `scripts/generate_eda_charts.py`, `notebooks/02_eda_visuals.ipynb`, `images/*.svg`, `docs/eda_visual_insights.md` | Done |
| **Day 6** | Dashboard & DAX | Build 2-page interactive dashboard (Executive Overview + Profitability & Discounts) + Power BI DAX library & build blueprint | `scripts/build_dashboard.py`, `dashboard/superstore_interactive_dashboard.html`, `dashboard/powerbi_dax_measures.dax`, `dashboard/powerbi_build_guide.md` | Done |
| **Day 7** | Storytelling & Final Polish | Add final visuals, key quantitative insights, actionable business recommendations, and interview talking points | Updated `README.md` | Pending |

---

## Stakeholder Definition of Done

- [ ] Every chart and SQL query links directly back to one of the 12 business questions.
- [ ] All numbers match consistently across Python, SQL, and Power BI.
- [ ] At least 3–5 concrete, quantified business recommendations (no vague statements).
- [ ] Clean commit history showing genuine step-by-step progress across days.
