# Business Requirements — Space Mission Analytics

## 1. Project Objective
Build an end-to-end data analysis pipeline, interactive executive dashboard, and analytical report for 500 weekly space missions launching from `2025-01-01` onward (`space_missions_dataset_1_.csv`). The solution transforms raw mission telemetry and cost logs into validated metrics that help leadership optimize launch vehicle selection, budget allocation, fuel efficiency, crew sizing, and scientific return on investment.

---

## 2. Stakeholders
| Stakeholder Group | Role | Primary Interest |
| :--- | :--- | :--- |
| **Mission Control & Operations Leadership** | Strategic Decision-Makers | Mission success rates, launch vehicle reliability, cadence planning |
| **Program Finance & Budget Office** | Cost & ROI Oversight | Mission cost trends, cost per year, cost per scientific yield point |
| **Propulsion & Engineering Teams** | Technical Optimization | Fuel consumption vs. distance, payload capacity, vehicle performance |
| **Science & Exploration Directorate** | Research Prioritization | Scientific yield by mission type and target body, crew impact on outcomes |
| **Data & Analytics Team** | Pipeline & BI Owners | Data quality, schema consistency, reproducible ETL, dashboard accuracy |

---

## 3. Scope

### In Scope
- Ingestion, inspection, cleaning, and feature engineering of all 500 rows and 15 columns in `space_missions_dataset_1_.csv`.
- Data quality flagging for `Target Type` vs. `Target Name` mismatches (preserved in the dataset with a flag column rather than silently dropped).
- Export of standardized datasets (`missions_clean.csv` and `missions_clean.json`) for analytics and web visualization.
- Interactive dark-mode web dashboard (`HTML`, `CSS`, `JavaScript`, `Chart.js`) with dynamic KPIs, multi-dimensional filters, 5 charts, and a searchable/sortable mission table.
- Static `matplotlib` visualizations (`PNG`) and a 10-insight executive report (`insights_report.md`).
- Full technical documentation covering backend functions, file connectivity, and end-to-end data flow.

### Out of Scope
- Real-time telemetry streaming or live external API integration.
- Predictive machine learning deployment or automated mission scheduling.
- User authentication, role-based access control, or database server hosting.

---

## 4. Functional Requirements
1. **Data Ingestion & Inspection (`FR-01`):** Load the raw CSV and report shape, column data types, null counts, duplicate counts, IQR-based outlier counts, and summary statistics (`describe()`).
2. **Data Cleaning & Validation (`FR-02`):** Standardize all column names to `snake_case`, parse `Launch Date` as a date, enforce `Mission Success (%)` within `[0, 100]`, ensure numeric metrics are non-negative, and remove exact duplicate rows.
3. **Domain Consistency Flagging (`FR-03`):** Identify and flag rows where `Target Type` conflicts with the astronomical classification of `Target Name` (e.g., `Mars` labeled as `Asteroid`, `Ceres` labeled as `Moon`) and report the exact mismatch count without deleting records.
4. **Feature Engineering (`FR-04`):** Derive `launch_year`, `launch_month`, `cost_per_year`, `cost_per_yield`, `fuel_per_light_year`, and `success_category` (`Low`, `Medium`, `High`).
5. **Data Export (`FR-05`):** Export cleaned, enriched records to `data/processed/missions_clean.csv` and `data/processed/missions_clean.json`.
6. **Interactive Dashboard (`FR-06`):** Display 5 KPI cards (Total Missions, Total Cost, Average Success %, Average Scientific Yield, Total Crew), 4 filters (Mission Type, Target Type, Launch Vehicle, Launch Year), 5 synchronized Chart.js visualizations, and a searchable, sortable mission table.
7. **Analytical Reporting (`FR-07`):** Generate `matplotlib` PNG charts and compile `reporting/insights_report.md` addressing all 10 business problems with numbers, recommendations, and a 5-line executive summary.

---

## 5. Data Requirements
- **Source File:** `data/raw/space_missions_dataset_1_.csv` (500 rows × 15 columns, weekly launch schedule starting `2025-01-01`).
- **Required Input Schema:**
  - Categorical / Text: `Mission ID`, `Mission Name`, `Target Type`, `Target Name`, `Mission Type`, `Launch Vehicle`
  - Date: `Launch Date`
  - Numeric: `Distance from Earth (light-years)`, `Mission Duration (years)`, `Mission Cost (billion USD)`, `Scientific Yield (points)`, `Crew Size`, `Mission Success (%)`, `Fuel Consumption (tons)`, `Payload Weight (tons)`
- **Data Integrity Rules:**
  - `Mission ID` must be unique after deduplication.
  - `Mission Success (%)` must fall between `0` and `100` inclusive.
  - Distance, duration, cost, scientific yield, crew size, fuel consumption, and payload weight must be `>= 0`.
  - Records with `Target Type` / `Target Name` inconsistencies must be retained and explicitly flagged for analyst visibility.

---

## 6. Success Criteria
- **Pipeline Reliability:** `backend/main.py` runs end-to-end with zero unhandled exceptions and produces clean `missions_clean.csv` and `missions_clean.json`.
- **Data Completeness & Accuracy:** 100% of valid records preserved, column names standardized to `snake_case`, all 6 engineered features populated, and all target-mismatch rows flagged and counted.
- **Dashboard Responsiveness:** `frontend/index.html` loads `missions_clean.json` cleanly, renders cleanly across desktop and mobile viewports, and updates all 5 KPIs, 5 charts, and the data table instantaneously upon filter changes.
- **Analytical Coverage:** All 10 business problems in `business/business_problems.md` are directly answered with verified metrics and charts in `reporting/insights_report.md`.
- **Documentation Completeness:** Function signatures, file connectivity, and end-to-end data flow are fully documented in `documentation/`.
