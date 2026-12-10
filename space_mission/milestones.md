# Space Mission Project Milestones

This document defines the six execution milestones for the **Space Mission** data analysis and dashboard project.

---

## Milestone 1: Business Understanding

- **Goal:** Define project objectives, analytical scope, stakeholder needs, and the exact business questions to answer using the 500-mission dataset.
- **Tasks:**
  - Document project objectives, stakeholders, functional/data requirements, and success criteria.
  - Formulate 10 concrete business problems covering cost efficiency, reliability, scientific yield, distance/fuel scaling, crew impact, and temporal trends.
  - Map each business problem to its required dataset columns and corresponding visualization type.
- **Deliverables:**
  - `business/business_requirements.md`
  - `business/business_problems.md`
- **Expected Output:** Clear analytical specification and a 10-row problem-to-column-to-chart mapping table ready to guide backend engineering and dashboard design.

---

## Milestone 2: Data Preprocessing

- **Goal:** Build a modular, reproducible Python (`pandas`) ETL pipeline that inspects, cleans, validates, enriches, and exports the raw dataset.
- **Tasks:**
  - Implement modular scripts (`load_data.py`, `clean_data.py`, `feature_engineering.py`, `export_data.py`, `main.py`).
  - Inspect shape, data types, nulls, duplicates, IQR outliers, and `describe()` summary statistics.
  - Standardize column names to `snake_case`, parse `Launch Date`, validate numeric ranges (`Mission Success (%)` in `[0, 100]`, no negative values), and remove duplicates.
  - Flag `Target Type` vs. `Target Name` mismatches without deleting rows and report the mismatch count.
  - Engineer `launch_year`, `launch_month`, `cost_per_year`, `cost_per_yield`, `fuel_per_light_year`, and `success_category` (`Low`, `Medium`, `High`).
  - Export cleaned outputs for downstream analytics and dashboard consumption.
- **Deliverables:**
  - `backend/load_data.py`, `backend/clean_data.py`, `backend/feature_engineering.py`, `backend/export_data.py`, `backend/main.py`
  - `data/processed/missions_clean.csv`
  - `data/processed/missions_clean.json`
- **Expected Output:** Concise stage-by-stage terminal summaries and validated, enriched CSV/JSON datasets ready for visualization and reporting.

---

## Milestone 3: Dashboard

- **Goal:** Build an interactive, responsive, dark-mode space-themed web dashboard powered by `missions_clean.json`.
- **Tasks:**
  - Build semantic HTML layout, dark-mode space CSS theme, and responsive grid structure.
  - Load `missions_clean.json` via JavaScript and implement interactive filters (`Mission Type`, `Target Type`, `Launch Vehicle`, `Launch Year`).
  - Compute and dynamically update 5 KPI cards (Total Missions, Total Cost, Average Success %, Average Scientific Yield, Total Crew).
  - Render 5 interactive Chart.js charts (Missions by Type, Cost vs. Scientific Yield scatter, Success % by Launch Vehicle, Monthly Launch Trend, Fuel vs. Distance).
  - Build a searchable, sortable mission data table synchronized with active filters.
- **Deliverables:**
  - `frontend/index.html`
  - `frontend/style.css`
  - `frontend/script.js`
- **Expected Output:** A fully responsive, error-free dashboard where KPIs, all five charts, and the data table update live on filter, search, and sort actions.

---

## Milestone 4: Documentation

- **Goal:** Provide complete technical documentation covering backend functions, file connectivity, and end-to-end data flow.
- **Tasks:**
  - Document every backend function with its purpose, parameters, return value, and usage example.
  - Document exact file paths and data contracts connecting raw CSV, backend scripts, processed JSON/CSV, and frontend dashboard.
  - Create an end-to-end data flow diagram (Mermaid/text) detailing inputs and outputs of every stage from raw ingestion to reporting.
- **Deliverables:**
  - `documentation/function_documentation.md`
  - `documentation/data_connectivity.md`
  - `documentation/data_flow.md`
- **Expected Output:** Comprehensive, accurate reference docs enabling any developer or analyst to understand, run, and extend the pipeline.

---

## Milestone 5: Reporting

- **Goal:** Produce publication-ready `matplotlib` charts and an executive insights report answering all 10 business problems.
- **Tasks:**
  - Write a Python reporting script using `matplotlib` to generate high-resolution PNG charts from `missions_clean.csv`.
  - Quantify findings with exact metrics from the dataset for all 10 business problems.
  - Compile `insights_report.md` pairing each insight with its PNG chart, key numbers, and actionable business recommendation, plus a 5-line executive summary.
- **Deliverables:**
  - `reporting/*.png` (matplotlib chart files)
  - `reporting/insights_report.md`
- **Expected Output:** Verified PNG visualizations and a data-backed `insights_report.md` concluding with a concise 5-line executive summary.

---

## Milestone 6: Final Review

- **Goal:** Verify end-to-end integrity across folder structure, backend pipeline, processed outputs, dashboard, documentation, and reporting.
- **Tasks:**
  - Confirm all expected files and directories exist.
  - Execute `backend/main.py` end to end and verify clean outputs and zero runtime errors.
  - Verify the frontend dashboard loads `missions_clean.json` cleanly without console or rendering errors.
  - Produce a final verification checklist.
- **Deliverables:**
  - Verified project workspace and final completion checklist.
- **Expected Output:** All deliverables validated, pipeline running cleanly from `main.py`, and dashboard verified error-free.
