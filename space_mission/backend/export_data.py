"""Export utilities for saving processed Space Mission CSV and JSON files."""

from pathlib import Path
import pandas as pd


def export_processed_data(
    df: pd.DataFrame,
    csv_output_path: str | Path,
    json_output_path: str | Path,
) -> tuple[Path, Path]:
    """Export the processed DataFrame to CSV and records-oriented JSON.

    Args:
        df: Cleaned and feature-enriched DataFrame.
        csv_output_path: Destination path for ``missions_clean.csv``.
        json_output_path: Destination path for ``missions_clean.json``.

    Returns:
        Tuple of ``(csv_path, json_path)`` written to disk.
    """
    csv_path = Path(csv_output_path)
    json_path = Path(json_output_path)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)

    export_df = df.copy()
    # Format launch_date consistently as ISO YYYY-MM-DD strings across CSV and JSON.
    if pd.api.types.is_datetime64_any_dtype(export_df["launch_date"]):
        export_df["launch_date"] = export_df["launch_date"].dt.strftime("%Y-%m-%d")

    export_df.to_csv(csv_path, index=False)
    export_df.to_json(json_path, orient="records", indent=2)

    return csv_path, json_path


def print_export_summary(csv_path: Path, json_path: Path, row_count: int) -> None:
    """Print a short summary of the exported artifacts.

    Args:
        csv_path: Path to exported CSV file.
        json_path: Path to exported JSON file.
        row_count: Number of rows written.
    """
    print(f"[Export] Saved {row_count} records to {csv_path.name} and {json_path.name}")
