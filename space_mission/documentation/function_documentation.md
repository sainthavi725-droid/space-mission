# Backend Function Documentation

## `backend/load_data.py`

### `load_raw_data(csv_path)`
- **Purpose:** Load the raw CSV or raise a clear file/value error.
- **Parameters:** `csv_path: str | Path` - source CSV path.
- **Returns:** `pd.DataFrame`
- **Example:** `df = load_raw_data("data/raw/space_missions_dataset_1_.csv")`

### `detect_iqr_outliers(df)`
- **Purpose:** Count 1.5-IQR outliers in every numeric column.
- **Parameters:** `df: pd.DataFrame`
- **Returns:** `dict[str, int]`
- **Example:** `counts = detect_iqr_outliers(df)`

### `inspect_data(df)`
- **Purpose:** Inspect shape, types, nulls, duplicates, outliers, and summary statistics.
- **Returns:** `dict[str, Any]`
- **Example:** `report = inspect_data(df)`

### `print_inspection_summary(report)`
- **Purpose:** Print concise ingestion and inspection metrics.
- **Parameters:** Inspection report dictionary.
- **Example:** `print_inspection_summary(report)`

## `backend/clean_data.py`

### `standardize_columns(df)`
- Converts raw headers to snake case.
- Returns a copied, normalized DataFrame.
- Example: `clean = standardize_columns(df)`

### `validate_and_clean(df)`
- Parses dates, trims text, removes duplicate records/IDs, clips invalid ranges, and adds `target_mismatch_flag`.
- **Returns:** `(cleaned_df, cleaning_metrics)`
- Example: `clean, metrics = validate_and_clean(df)`

### `print_cleaning_summary(metrics)`
- Prints duplicate, range, and target-mismatch counts.

## `backend/feature_engineering.py`

### `categorize_success(success_pct)`
- Maps success to `Low (<75)`, `Medium (75-89)`, or `High (>=90)`.

### `engineer_features(df)`
- Adds `launch_year`, `launch_month`, `cost_per_year`, `cost_per_yield`, `fuel_per_light_year`, and `success_category`.
- Zero denominators are converted to `NaN`; other values are preserved.
- Example: `features = engineer_features(clean)`

### `print_feature_summary(df)`
- Prints engineered column count and success-tier distribution.

## `backend/export_data.py`

### `export_processed_data(df, csv_output_path, json_output_path)`
- Writes record-oriented CSV and JSON outputs.
- **Returns:** `(csv_path, json_path)`

### `print_export_summary(csv_path, json_path, row_count)`
- Prints the output filenames and row count.

## `backend/main.py`

### `run_pipeline(project_root=None)`
- Executes the load, inspect, clean, engineer, and export stages.
- `project_root` defaults to the `space_mission` directory containing `backend/`.
- Example: `run_pipeline()`

## `backend/generate_raw_data.py`

### `generate_raw_data(row_count=500)`
- Generates reproducible synthetic mission data matching the raw schema.
- Example: `df = generate_raw_data()`
