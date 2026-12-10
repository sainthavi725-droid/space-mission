# End-to-End Data Flow

```mermaid
flowchart LR
    G[generate_raw_data.py] --> R[data/raw/space_missions_dataset_1_.csv]
    R --> L[load_data.py]
    L --> I[inspect_data]
    I --> C[clean_data.py]
    C --> F[feature_engineering.py]
    F --> E[export_data.py]
    E --> CSV[data/processed/missions_clean.csv]
    E --> JSON[data/processed/missions_clean.json]
    JSON --> FE[frontend dashboard]
    CSV --> RP[generate_report.py]
    RP --> PNG[reporting/*.png]
    RP --> MD[reporting/insights_report.md]
```

## Stage outputs

1. **Generate:** raw 15-column CSV.
2. **Load/Inspect:** DataFrame plus shape, types, nulls, duplicates, IQR outliers, and describe statistics.
3. **Clean:** standardized columns, valid ranges, deduplicated mission IDs, target mismatch flag.
4. **Engineer:** temporal, cost, fuel, yield, and success-tier features.
5. **Export:** clean CSV and JSON.
6. **Dashboard:** live KPIs, filters, charts, search, and sorting.
7. **Reporting:** quantitative PNG charts and Markdown insights.
