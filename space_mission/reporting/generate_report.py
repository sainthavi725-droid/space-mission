"""Generate publication-ready charts and an executive insights report."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


plt.style.use("dark_background")
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "missions_clean.csv"
REPORT_DIR = ROOT / "reporting"


def save_bar_chart(labels, values, title, filename, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(labels, values, color="#62d9ff", edgecolor="#d8efff")
    ax.set_title(title, fontsize=15, pad=12)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.2)
    plt.xticks(rotation=35, ha="right")
    fig.tight_layout()
    fig.savefig(REPORT_DIR / filename, dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    df = pd.read_csv(DATA)
    df["launch_date"] = pd.to_datetime(df["launch_date"])
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    mission_roi = df.groupby("mission_type").agg(
        cost_per_yield=("cost_per_yield", "mean"),
        scientific_yield=("scientific_yield_points", "mean"),
    )
    save_bar_chart(mission_roi.index, mission_roi["scientific_yield"] / mission_roi["cost_per_yield"],
                   "Scientific Yield per Unit of Cost by Mission Type",
                   "01_scientific_roi.png", "Mission Type", "Yield per cost ratio")

    vehicle_success = df.groupby("launch_vehicle")["mission_success_pct"].mean()
    save_bar_chart(vehicle_success.index, vehicle_success.values,
                   "Average Mission Success by Launch Vehicle",
                   "02_vehicle_reliability.png", "Launch Vehicle", "Success (%)")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].scatter(df["distance_from_earth_ly"], df["mission_cost_billion_usd"], alpha=.55, color="#a78bfa")
    axes[0].set(xlabel="Distance (light-years)", ylabel="Cost (billion USD)", title="Cost vs Distance")
    axes[1].scatter(df["distance_from_earth_ly"], df["fuel_consumption_tons"], alpha=.55, color="#22d3a7")
    axes[1].set(xlabel="Distance (light-years)", ylabel="Fuel (tons)", title="Fuel vs Distance")
    fig.tight_layout()
    fig.savefig(REPORT_DIR / "03_distance_scaling.png", dpi=180)
    plt.close(fig)

    crew_bins = pd.cut(df["crew_size"], bins=[-1, 5, 10, 15, 20, 25, 31])
    crew_success = df.groupby(crew_bins, observed=True)["mission_success_pct"].mean()
    save_bar_chart([str(v) for v in crew_success.index], crew_success.values,
                   "Mission Success across Crew Size Tiers",
                   "04_crew_impact.png", "Crew Size Tier", "Average Success (%)")

    monthly = df.groupby(["launch_year", "launch_month"]).agg(
        cost=("mission_cost_billion_usd", "mean"),
        success=("mission_success_pct", "mean"),
    ).reset_index()
    monthly["period"] = pd.to_datetime(
        monthly["launch_year"].astype(str) + "-" + monthly["launch_month"].astype(str).str.zfill(2) + "-01"
    )
    fig, ax1 = plt.subplots(figsize=(12, 6))
    ax1.plot(monthly["period"], monthly["cost"], color="#62d9ff", marker="o", label="Average cost")
    ax1.set_xlabel("Launch Month")
    ax1.set_ylabel("Average Cost (billion USD)", color="#62d9ff")
    ax2 = ax1.twinx()
    ax2.plot(monthly["period"], monthly["success"], color="#f472b6", marker="o", label="Average success")
    ax2.set_ylabel("Average Success (%)", color="#f472b6")
    ax1.grid(alpha=.2)
    fig.tight_layout()
    fig.savefig(REPORT_DIR / "05_temporal_trends.png", dpi=180)
    plt.close(fig)

    mission_counts = df["mission_type"].value_counts()
    save_bar_chart(mission_counts.index, mission_counts.values,
                   "Mission Portfolio Distribution",
                   "06_portfolio_distribution.png", "Mission Type", "Mission Count")

    fig, ax = plt.subplots(figsize=(10, 7))
    for mission_type, group in df.groupby("mission_type"):
        ax.scatter(group["mission_cost_billion_usd"], group["scientific_yield_points"], alpha=.55, label=mission_type)
    ax.set(xlabel="Cost (billion USD)", ylabel="Scientific Yield", title="Cost vs Scientific Yield")
    ax.legend()
    fig.tight_layout()
    fig.savefig(REPORT_DIR / "07_cost_yield_tradeoff.png", dpi=180)
    plt.close(fig)

    payload_fuel = df.groupby("launch_vehicle").agg(payload=("payload_weight_tons", "mean"),
                                                    fuel_per_ly=("fuel_per_light_year", "mean"))
    fig, ax1 = plt.subplots(figsize=(11, 6))
    ax1.bar(payload_fuel.index, payload_fuel["payload"], color="#62d9ff", label="Payload")
    ax1.set_ylabel("Average Payload (tons)")
    ax2 = ax1.twinx()
    ax2.plot(payload_fuel.index, payload_fuel["fuel_per_ly"], color="#f472b6", marker="o", label="Fuel per LY")
    ax2.set_ylabel("Average Fuel per Light-Year")
    ax1.set_title("Payload and Fuel Efficiency by Launch Vehicle")
    ax1.tick_params(axis="x", rotation=35)
    fig.tight_layout()
    fig.savefig(REPORT_DIR / "08_payload_fuel_efficiency.png", dpi=180)
    plt.close(fig)

    target_stats = df.groupby("target_name").agg(
        cost_per_year=("cost_per_year", "mean"),
        duration=("mission_duration_years", "mean"),
        success=("mission_success_pct", "mean"),
    )
    save_bar_chart(target_stats.index, target_stats["cost_per_year"],
                   "Average Cost per Year by Target",
                   "09_target_difficulty.png", "Target Name", "Cost per Year")

    mismatch = pd.crosstab(df["target_name"], df["target_mismatch_flag"])
    mismatch.plot(kind="bar", stacked=True, figsize=(11, 6), color=["#62d9ff", "#f472b6"])
    plt.title("Valid vs Mismatched Target Records")
    plt.xlabel("Target Name")
    plt.ylabel("Mission Count")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "10_target_data_quality.png", dpi=180)
    plt.close()

    def metric(groupby, value):
        result = df.groupby(groupby)[value].mean().sort_values(ascending=False)
        return f"{result.index[0]} ({result.iloc[0]:.2f})"

    mismatch_count = int(df["target_mismatch_flag"].sum())
    best_vehicle = vehicle_success.sort_values(ascending=False).index[0]
    best_type = mission_roi["scientific_yield"].div(mission_roi["cost_per_yield"]).sort_values(ascending=False).index[0]
    executive = [
        f"{best_type} provides the strongest model-level scientific-yield-to-cost result.",
        f"{best_vehicle} has the highest average mission success rate at {vehicle_success.max():.2f}%.",
        f"The portfolio contains {len(df)} missions totaling ${df['mission_cost_billion_usd'].sum():.2f} billion.",
        f"Average scientific yield is {df['scientific_yield_points'].mean():.2f} points with average success {df['mission_success_pct'].mean():.2f}%.",
        f"Data quality review flagged {mismatch_count} target classification mismatches for analyst review.",
    ]

    lines = [
        "# Space Mission Insights Report",
        "",
        "## Executive Summary",
        "",
    ]
    lines.extend(f"{index}. {line}" for index, line in enumerate(executive, 1))
    problems = [
        ("Scientific ROI by Mission Type", "01_scientific_roi.png",
         f"Highest modeled scientific yield efficiency: {best_type}.",
         "Prioritize the strongest mission type after controlling for target complexity."),
        ("Launch Vehicle Reliability", "02_vehicle_reliability.png",
         f"Best average success: {best_vehicle} at {vehicle_success.max():.2f}%.",
         "Favor high-reliability vehicles for high-value payloads."),
        ("Cost and Fuel Scaling", "03_distance_scaling.png",
         f"Cost-distance correlation: {df['distance_from_earth_ly'].corr(df['mission_cost_billion_usd']):.3f}; fuel-distance correlation: {df['distance_from_earth_ly'].corr(df['fuel_consumption_tons']):.3f}.",
         "Budget reserve and fuel planning should scale with mission distance."),
        ("Crew Impact", "04_crew_impact.png",
         f"Success range across crew tiers: {crew_success.min():.2f}% to {crew_success.max():.2f}%.",
         "Test crew-size tiers operationally rather than assuming linear gains."),
        ("Temporal Trends", "05_temporal_trends.png",
         f"Average monthly cost: {monthly['cost'].mean():.2f} billion USD; average success: {monthly['success'].mean():.2f}%.",
         "Monitor monthly cost and success together during portfolio planning."),
        ("Portfolio Distribution", "06_portfolio_distribution.png",
         f"Largest mission segment: {mission_counts.index[0]} with {mission_counts.iloc[0]} missions.",
         "Balance capacity toward strategic gaps instead of the largest segment alone."),
        ("Cost vs Scientific Yield", "07_cost_yield_tradeoff.png",
         f"Cost-yield correlation: {df['mission_cost_billion_usd'].corr(df['scientific_yield_points']):.3f}.",
         "Use cost-yield efficiency, not budget size alone, to prioritize missions."),
        ("Payload and Fuel Efficiency", "08_payload_fuel_efficiency.png",
         f"Average payload: {df['payload_weight_tons'].mean():.2f} tons; average fuel per LY: {df['fuel_per_light_year'].mean():.2f} tons.",
         "Compare payload capacity and fuel intensity jointly for vehicle selection."),
        ("Target Difficulty", "09_target_difficulty.png",
         f"Highest average cost per year: {target_stats['cost_per_year'].idxmax()} ({target_stats['cost_per_year'].max():.2f}).",
         "Increase contingency and duration planning for the highest-cost target profile."),
        ("Target Data Quality", "10_target_data_quality.png",
         f"{mismatch_count} of {len(df)} records have target type/name mismatches.",
         "Correct source classifications before using target-level reporting."),
    ]
    for index, (title, chart, finding, recommendation) in enumerate(problems, 1):
        lines.extend([
            "",
            f"## {index}. {title}",
            "",
            f"**Finding:** {finding}",
            "",
            f"**Recommendation:** {recommendation}",
            "",
            f"![{title}](./{chart})",
        ])
    (REPORT_DIR / "insights_report.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"[Report] Wrote 10 PNG charts and insights_report.md to {REPORT_DIR}")


if __name__ == "__main__":
    main()
