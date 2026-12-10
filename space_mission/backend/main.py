"""End-to-end backend ETL pipeline for the Space Mission dataset."""

from pathlib import Path

from clean_data import print_cleaning_summary, validate_and_clean
from export_data import export_processed_data, print_export_summary
from feature_engineering import engineer_features, print_feature_summary
from load_data import inspect_data, load_raw_data, print_inspection_summary


def run_pipeline(project_root: Path | None = None) -> None:
    """Execute load, inspect, clean, feature engineering, and export stages.

    Args:
        project_root: Root directory of ``space_mission/``. Defaults to parent of ``backend/``.
    """
    root = project_root or Path(__file__).resolve().parent.parent
    raw_csv = root / "data" / "raw" / "space_missions_dataset_1_.csv"
    clean_csv = root / "data" / "processed" / "missions_clean.csv"
    clean_json = root / "data" / "processed" / "missions_clean.json"

    raw_df = load_raw_data(raw_csv)
    inspection = inspect_data(raw_df)
    print_inspection_summary(inspection)

    cleaned_df, cleaning_metrics = validate_and_clean(raw_df)
    print_cleaning_summary(cleaning_metrics)

    enriched_df = engineer_features(cleaned_df)
    print_feature_summary(enriched_df)

    csv_out, json_out = export_processed_data(enriched_df, clean_csv, clean_json)
    print_export_summary(csv_out, json_out, len(enriched_df))


if __name__ == "__main__":
    run_pipeline()
