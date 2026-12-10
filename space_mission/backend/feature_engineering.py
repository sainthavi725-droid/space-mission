"""Feature engineering utilities for Space Mission analytics."""

import numpy as np
import pandas as pd


def categorize_success(success_pct: float) -> str:
    """Assign a discrete success tier from a percentage value.

    Thresholds:
        - ``Low``: ``< 75%``
        - ``Medium``: ``75% <= x < 90%``
        - ``High``: ``>= 90%``

    Args:
        success_pct: Mission success percentage between 0 and 100.

    Returns:
        One of ``"Low"``, ``"Medium"``, or ``"High"``.
    """
    if success_pct < 75.0:
        return "Low"
    if success_pct < 90.0:
        return "Medium"
    return "High"


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add temporal, financial, efficiency, and categorical features.

    Engineered columns:
        - ``launch_year`` (int)
        - ``launch_month`` (int, 1-12)
        - ``cost_per_year`` (billion USD / year)
        - ``cost_per_yield`` (billion USD / yield point)
        - ``fuel_per_light_year`` (tons / light-year)
        - ``success_category`` (``Low``, ``Medium``, ``High``)

    Args:
        df: Cleaned Space Mission DataFrame.

    Returns:
        Enriched copy of the DataFrame with new feature columns.
    """
    enriched = df.copy()

    # Temporal features from parsed launch_date.
    enriched["launch_year"] = enriched["launch_date"].dt.year.astype(int)
    enriched["launch_month"] = enriched["launch_date"].dt.month.astype(int)

    # Guard against zero denominators to prevent inf values.
    duration = enriched["mission_duration_years"].replace(0, np.nan)
    yield_pts = enriched["scientific_yield_points"].replace(0, np.nan)
    distance = enriched["distance_from_earth_ly"].replace(0, np.nan)

    enriched["cost_per_year"] = (enriched["mission_cost_billion_usd"] / duration).round(4)
    enriched["cost_per_yield"] = (enriched["mission_cost_billion_usd"] / yield_pts).round(4)
    enriched["fuel_per_light_year"] = (enriched["fuel_consumption_tons"] / distance).round(4)

    enriched["success_category"] = enriched["mission_success_pct"].apply(categorize_success)

    return enriched


def print_feature_summary(df: pd.DataFrame) -> None:
    """Print a short summary of newly engineered features.

    Args:
        df: Feature-enriched DataFrame.
    """
    category_counts = df["success_category"].value_counts().to_dict()
    print(
        f"[Features] Added 6 engineered columns ({df.shape[1]} total cols) | "
        f"Success tiers: {category_counts}"
    )
