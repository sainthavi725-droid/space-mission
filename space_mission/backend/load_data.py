"""Data ingestion and initial inspection utilities for Space Mission analytics."""

from pathlib import Path
from typing import Any
import pandas as pd


def load_raw_data(csv_path: str | Path) -> pd.DataFrame:
    """Load the raw space missions CSV file into a DataFrame.

    Args:
        csv_path: Path to the raw CSV dataset.

    Returns:
        Raw DataFrame loaded from disk.

    Raises:
        FileNotFoundError: If ``csv_path`` does not exist.
    """
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Raw dataset not found at: {path}")
    if path.stat().st_size == 0:
        raise ValueError(f"Raw dataset is empty: {path}")
    try:
        return pd.read_csv(path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Raw dataset contains no CSV columns: {path}") from exc


def detect_iqr_outliers(df: pd.DataFrame) -> dict[str, int]:
    """Count IQR-based outliers for every numeric column in a DataFrame.

    Uses the standard 1.5 * IQR fence below Q1 and above Q3.

    Args:
        df: Input DataFrame to evaluate.

    Returns:
        Mapping of numeric column name to detected outlier count.
    """
    outlier_counts: dict[str, int] = {}
    numeric_cols = df.select_dtypes(include="number").columns

    for col in numeric_cols:
        series = df[col].dropna()
        if series.empty:
            outlier_counts[col] = 0
            continue
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        mask = (series < lower_bound) | (series > upper_bound)
        outlier_counts[col] = int(mask.sum())

    return outlier_counts


def inspect_data(df: pd.DataFrame) -> dict[str, Any]:
    """Inspect dataset shape, dtypes, nulls, duplicates, IQR outliers, and summary stats.

    Args:
        df: Raw DataFrame to inspect.

    Returns:
        Dictionary containing inspection metrics and the ``describe()`` DataFrame.
    """
    null_counts = {col: int(cnt) for col, cnt in df.isna().sum().items()}
    duplicate_count = int(df.duplicated().sum())
    outlier_counts = detect_iqr_outliers(df)
    summary_stats = df.describe(include="all")

    report: dict[str, Any] = {
        "shape": df.shape,
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "nulls": null_counts,
        "total_nulls": sum(null_counts.values()),
        "duplicates": duplicate_count,
        "iqr_outliers": outlier_counts,
        "describe": summary_stats,
    }
    return report


def print_inspection_summary(report: dict[str, Any]) -> None:
    """Print a concise summary of the dataset inspection results.

    Args:
        report: Inspection dictionary produced by ``inspect_data``.
    """
    rows, cols = report["shape"]
    total_outliers = sum(report["iqr_outliers"].values())
    print(
        f"[Inspect] Loaded {rows} rows x {cols} columns | "
        f"Nulls: {report['total_nulls']} | Duplicates: {report['duplicates']} | "
        f"IQR outliers (total across numeric cols): {total_outliers}"
    )
    print("[Inspect] Column dtypes:", report["dtypes"])
    print("[Inspect] IQR outliers by column:", report["iqr_outliers"])
    print("[Inspect] Describe summary (numeric):")
    print(report["describe"].select_dtypes(include="number").round(2).to_string())
