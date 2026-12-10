"""Data cleaning, range validation, and domain quality checks."""

import re
from typing import Any
import pandas as pd


COLUMN_RENAMES: dict[str, str] = {
    "Mission ID": "mission_id",
    "Mission Name": "mission_name",
    "Launch Date": "launch_date",
    "Target Type": "target_type",
    "Target Name": "target_name",
    "Mission Type": "mission_type",
    "Distance from Earth (light-years)": "distance_from_earth_ly",
    "Mission Duration (years)": "mission_duration_years",
    "Mission Cost (billion USD)": "mission_cost_billion_usd",
    "Scientific Yield (points)": "scientific_yield_points",
    "Crew Size": "crew_size",
    "Mission Success (%)": "mission_success_pct",
    "Fuel Consumption (tons)": "fuel_consumption_tons",
    "Payload Weight (tons)": "payload_weight_tons",
    "Launch Vehicle": "launch_vehicle",
}

EXPECTED_TARGET_TYPE: dict[str, str] = {
    "Betelgeuse": "Star",
    "Proxima b": "Exoplanet",
    "Mars": "Planet",
    "Ceres": "Asteroid",
    "Titan": "Moon",
    "Io": "Moon",
    "Europa": "Moon",
}

NON_NEGATIVE_COLUMNS: list[str] = [
    "distance_from_earth_ly",
    "mission_duration_years",
    "mission_cost_billion_usd",
    "scientific_yield_points",
    "crew_size",
    "mission_success_pct",
    "fuel_consumption_tons",
    "payload_weight_tons",
]


def _to_snake_case(name: str) -> str:
    """Convert an arbitrary column header into clean ``snake_case``.

    Args:
        name: Original column name.

    Returns:
        Normalized ``snake_case`` column name.
    """
    if name in COLUMN_RENAMES:
        return COLUMN_RENAMES[name]
    cleaned = name.replace("%", "pct")
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", cleaned.strip().lower())
    return cleaned.strip("_")


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize all DataFrame column names to ``snake_case``.

    Args:
        df: Input DataFrame with raw headers.

    Returns:
        Copy of DataFrame with ``snake_case`` column names.
    """
    result = df.copy()
    result.columns = [_to_snake_case(col) for col in result.columns]
    return result


def validate_and_clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Clean columns, parse dates, validate numeric ranges, deduplicate, and flag target mismatches.

    Rows with ``Target Type`` vs. ``Target Name`` mismatches are flagged in
    ``target_mismatch_flag`` and preserved rather than deleted.

    Args:
        df: Raw DataFrame.

    Returns:
        Tuple of ``(cleaned_df, cleaning_metrics)``.
    """
    cleaned = standardize_columns(df)

    # Trim whitespace from string fields to keep categorical comparisons reliable.
    text_cols = cleaned.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        cleaned[col] = cleaned[col].astype(str).str.strip()

    # Parse launch_date as datetime.
    cleaned["launch_date"] = pd.to_datetime(cleaned["launch_date"], errors="raise")

    # Remove exact duplicate rows and duplicate mission IDs if present.
    before_dedup = len(cleaned)
    cleaned = cleaned.drop_duplicates()
    if "mission_id" in cleaned.columns:
        cleaned = cleaned.drop_duplicates(subset=["mission_id"], keep="first")
    duplicates_removed = before_dedup - len(cleaned)

    # Validate non-negative numeric columns and Mission Success (%) in [0, 100].
    negative_violations = 0
    for col in NON_NEGATIVE_COLUMNS:
        if col in cleaned.columns:
            neg_mask = cleaned[col] < 0
            negative_violations += int(neg_mask.sum())
            if neg_mask.any():
                cleaned.loc[neg_mask, col] = cleaned[col].clip(lower=0)

    success_out_of_range = 0
    if "mission_success_pct" in cleaned.columns:
        range_mask = (cleaned["mission_success_pct"] < 0) | (cleaned["mission_success_pct"] > 100)
        success_out_of_range = int(range_mask.sum())
        if range_mask.any():
            cleaned["mission_success_pct"] = cleaned["mission_success_pct"].clip(lower=0, upper=100)

    # Data quality check: flag rows where Target Type disagrees with Target Name.
    expected_types = cleaned["target_name"].map(EXPECTED_TARGET_TYPE)
    cleaned["target_mismatch_flag"] = expected_types.isna() | (cleaned["target_type"] != expected_types)
    mismatch_count = int(cleaned["target_mismatch_flag"].sum())

    cleaned = cleaned.reset_index(drop=True)

    metrics: dict[str, Any] = {
        "rows_after_clean": len(cleaned),
        "duplicates_removed": duplicates_removed,
        "negative_violations_clipped": negative_violations,
        "success_out_of_range_clipped": success_out_of_range,
        "target_mismatch_count": mismatch_count,
    }
    return cleaned, metrics


def print_cleaning_summary(metrics: dict[str, Any]) -> None:
    """Print a short summary of the cleaning and data quality checks.

    Args:
        metrics: Metrics dictionary returned by ``validate_and_clean``.
    """
    print(
        f"[Clean] Rows: {metrics['rows_after_clean']} | "
        f"Duplicates removed: {metrics['duplicates_removed']} | "
        f"Range fixes (neg/success): {metrics['negative_violations_clipped']}/"
        f"{metrics['success_out_of_range_clipped']} | "
        f"Target Type/Name mismatches flagged (retained): {metrics['target_mismatch_count']}"
    )
