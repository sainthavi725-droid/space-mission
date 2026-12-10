"""Generate a reproducible 500-row raw Space Mission dataset."""

from pathlib import Path
import numpy as np
import pandas as pd


MISSION_TYPES = ["Colonization", "Exploration", "Mining", "Research"]
TARGETS = [
    ("Planet", "Mars"),
    ("Moon", "Titan"),
    ("Moon", "Io"),
    ("Moon", "Europa"),
    ("Asteroid", "Ceres"),
    ("Exoplanet", "Proxima b"),
    ("Star", "Betelgeuse"),
]
LAUNCH_VEHICLES = ["SLS", "Starship", "Ariane 6", "Falcon Heavy"]


def generate_raw_data(row_count: int = 500) -> pd.DataFrame:
    """Create realistic synthetic mission records with the documented raw schema."""
    rng = np.random.default_rng(2026)
    target_choices = [rng.choice(len(TARGETS)) for _ in range(row_count)]
    target_types = np.array([TARGETS[index][0] for index in target_choices])
    target_names = np.array([TARGETS[index][1] for index in target_choices])

    # Preserve a small set of target classification mismatches for the quality check.
    mismatch_indices = rng.choice(row_count, size=max(1, row_count // 20), replace=False)
    mismatch_types = ["Planet", "Moon", "Asteroid", "Exoplanet", "Star"]
    target_types[mismatch_indices] = [
        mismatch_types[rng.integers(0, len(mismatch_types))]
        for _ in mismatch_indices
    ]

    mission_types = rng.choice(MISSION_TYPES, size=row_count)
    launch_vehicles = rng.choice(LAUNCH_VEHICLES, size=row_count)
    launch_dates = pd.date_range("2025-01-01", periods=row_count, freq="7D")
    distance = np.round(rng.uniform(0.5, 600.0, row_count), 2)
    duration = np.round(rng.uniform(0.5, 12.0, row_count), 2)
    cost = np.round(rng.uniform(1.0, 25.0, row_count) + distance / 80.0, 2)
    yield_points = np.round(rng.uniform(40.0, 1000.0, row_count) + distance / 4.0, 2)
    crew_size = rng.integers(0, 31, size=row_count)
    success = np.round(np.clip(rng.normal(82.0, 8.5, row_count), 55.0, 100.0), 2)
    fuel = np.round(rng.uniform(300.0, 15000.0, row_count) * (1 + distance / 600.0), 2)
    payload = np.round(rng.uniform(5.0, 180.0, row_count), 2)

    return pd.DataFrame(
        {
            "Mission ID": [f"SM-{index:04d}" for index in range(1, row_count + 1)],
            "Mission Name": [f"Mission {mission_type} {index}" for index, mission_type in enumerate(mission_types, start=1)],
            "Launch Date": launch_dates.strftime("%Y-%m-%d"),
            "Target Type": target_types,
            "Target Name": target_names,
            "Mission Type": mission_types,
            "Distance from Earth (light-years)": distance,
            "Mission Duration (years)": duration,
            "Mission Cost (billion USD)": cost,
            "Scientific Yield (points)": yield_points,
            "Crew Size": crew_size,
            "Mission Success (%)": success,
            "Fuel Consumption (tons)": fuel,
            "Payload Weight (tons)": payload,
            "Launch Vehicle": launch_vehicles,
        }
    )


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    output_path = project_root / "data" / "raw" / "space_missions_dataset_1_.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df = generate_raw_data()
    df.to_csv(output_path, index=False)
    print(f"[Generate] Wrote {len(df)} records to {output_path}")


if __name__ == "__main__":
    main()
