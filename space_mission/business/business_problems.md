# Business Problems — Space Mission Analytics

This document defines **10 core business problems** that the Space Mission dataset (`500` missions, `15` raw attributes plus engineered features) can answer, followed by a traceability table mapping each problem to its required dataset columns and visualization chart.

---

## The 10 Business Problems

1. **Scientific Return on Investment by Mission Type:** Which `Mission Type` (`Colonization`, `Exploration`, `Mining`, `Research`) delivers the highest scientific yield per billion USD spent (lowest `cost_per_yield` and highest yield efficiency)?
2. **Launch Vehicle Reliability Comparison:** Which `Launch Vehicle` (`SLS`, `Starship`, `Ariane 6`, `Falcon Heavy`) achieves the highest average `Mission Success (%)` and the largest share of `High` success-category missions?
3. **Cost and Fuel Scaling with Distance:** How strongly do `Mission Cost (billion USD)` and `Fuel Consumption (tons)` scale with `Distance from Earth (light-years)` across different mission profiles?
4. **Crew Size Impact on Mission Success:** Does a larger `Crew Size` correlate with higher `Mission Success (%)` or introduce operational risk across mission categories?
5. **Temporal Trends in Cost and Mission Success:** How do average `Mission Cost (billion USD)` and `Mission Success (%)` evolve over time across `launch_year` and `launch_month`?
6. **Mission Portfolio Distribution by Type:** How are the 500 scheduled launches distributed across `Mission Type` categories, and which mission objective dominates program capacity?
7. **Cost vs. Scientific Yield Trade-off:** Do higher-budget missions (`Mission Cost (billion USD)`) consistently produce greater `Scientific Yield (points)`, or do lower-cost missions outperform on efficiency?
8. **Payload Weight vs. Fuel Efficiency by Launch Vehicle:** How do `Payload Weight (tons)` and `fuel_per_light_year` vary across launch vehicles, and which rocket handles heavy payloads most fuel-efficiently?
9. **Target Body Difficulty and Cost per Year:** Which `Target Name` (`Titan`, `Betelgeuse`, `Mars`, `Proxima b`, `Ceres`, `Io`, `Europa`) and `Target Type` combinations require the highest `cost_per_year` and `Mission Duration (years)`, and how do their success rates compare?
10. **Data Quality & Target Classification Consistency:** How many mission records contain mismatches between `Target Type` and `Target Name` (e.g., `Mars` tagged as `Asteroid`, `Ceres` tagged as `Moon`), and how are those anomalies distributed across mission types or vehicles?

---

## Problem-to-Data & Chart Mapping Table

| # | Business Problem | Required Columns (Raw & Engineered) | Answering Chart |
| :-: | :--- | :--- | :--- |
| **1** | Scientific ROI by Mission Type | `mission_type`, `mission_cost_billion_usd`, `scientific_yield_points`, `cost_per_yield` | Horizontal Bar Chart (Avg Scientific Yield per Billion USD by Mission Type) |
| **2** | Launch Vehicle Reliability | `launch_vehicle`, `mission_success_pct`, `success_category` | Grouped / Bar Chart (Average Success % & Success Category Share by Launch Vehicle) |
| **3** | Cost & Fuel Scaling with Distance | `distance_from_earth_ly`, `fuel_consumption_tons`, `mission_cost_billion_usd`, `fuel_per_light_year` | Scatter Plot with Trendline (Fuel Consumption & Cost vs. Distance from Earth) |
| **4** | Crew Size Impact on Success | `crew_size`, `mission_success_pct`, `mission_type` | Binned Bar / Box or Scatter Plot (Mission Success % across Crew Size Tiers) |
| **5** | Cost & Success Trends Over Time | `launch_date`, `launch_year`, `launch_month`, `mission_cost_billion_usd`, `mission_success_pct` | Dual-Axis Line Chart (Monthly Launch Count, Avg Cost & Avg Success % Over Time) |
| **6** | Mission Portfolio by Type | `mission_id`, `mission_type` | Bar / Donut Chart (Mission Count & Share by Mission Type) |
| **7** | Cost vs. Scientific Yield Trade-off | `mission_cost_billion_usd`, `scientific_yield_points`, `mission_type` | Scatter Plot (Mission Cost vs. Scientific Yield colored by Mission Type) |
| **8** | Payload & Fuel Efficiency by Vehicle | `launch_vehicle`, `payload_weight_tons`, `fuel_consumption_tons`, `fuel_per_light_year` | Grouped Bar / Scatter Chart (Avg Payload Weight & Fuel per Light-Year by Vehicle) |
| **9** | Target Body Cost Intensity & Duration | `target_name`, `target_type`, `mission_duration_years`, `cost_per_year`, `mission_success_pct` | Heatmap / Multi-Bar Chart (Avg Cost per Year & Success % by Target Name) |
| **10** | Target Classification Data Quality | `target_type`, `target_name`, `target_mismatch_flag`, `mission_id` | Stacked Bar Chart (Valid vs. Mismatched Target Records by Target Name) |
