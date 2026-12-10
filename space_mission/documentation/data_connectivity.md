# Data Connectivity

| Artifact | Path | Contract |
|---|---|---|
| Raw source | `data/raw/space_missions_dataset_1_.csv` | 15 raw columns, 500 mission records |
| Generator | `backend/generate_raw_data.py` | Rebuilds reproducible raw data |
| Loader | `backend/load_data.py` | Returns a pandas DataFrame and inspection report |
| Cleaner | `backend/clean_data.py` | Standardized snake_case and cleaned/range-valid rows |
| Features | `backend/feature_engineering.py` | Adds six derived columns |
| Exporter | `backend/export_data.py` | Writes CSV and records JSON |
| Clean CSV | `data/processed/missions_clean.csv` | 22 columns, one mission per row |
| Clean JSON | `data/processed/missions_clean.json` | Frontend and reporting input |
| Dashboard | `frontend/script.js` | Fetches JSON relative to `frontend/` |
| Reporting | `reporting/generate_report.py` | Reads clean CSV and writes PNG plus Markdown |
| Pipeline entrypoint | `backend/main.py` | Wires all ETL stages |

## Processing contract

The 15 raw columns become snake_case names. The cleaner adds `target_mismatch_flag`, and feature engineering adds:

- `launch_year`
- `launch_month`
- `cost_per_year`
- `cost_per_yield`
- `fuel_per_light_year`
- `success_category`

No records are deleted for target mismatches. CSV and JSON exports contain the same 500 records and 22 columns.
