# Blinkit Delivery SLA Diagnostic — Decision Report

## Headline
Overall Sub-10-Minute Compliance is 79.01%, below the 80% target, with severe gaps in specific cluster-hour cells.

## Audience and Timeline
Audience: Regional Operations Director, Mumbai and Bengaluru. Review cadence: weekly. Data period: 5 October–1 November 2026.

## Data Source and Decision Required
Source: simulated project data exported from SQLite. Decide where to prioritise operational investigation and whether targeted resource or process changes should be tested.

## What We Found
- Overall compliance is 79.01%, against the 80% target.
- Final seven-day compliance was 76.14%, versus 80.97% in the first seven days.
- Whitefield–Lunch recorded 42.63%, the lowest cluster-band cell.
- Andheri–Evening recorded 48.49%; Koramangala–Evening recorded 59.54%.
- Fruits & Vegetables recorded 62.40%, compared with Dairy & Bread at 84.74%.

## Evidence
`cluster_band_cells.csv`; `daily_compliance.csv`; `category_compliance.csv`; `kpi_summary.csv`; `docs/dashboard_spec.md`; `Blinkit_SLA_Analysis.xlsx`.

## Recommendations
- Investigate Whitefield–Lunch first and review order flow, rider availability and dispatch processes.
- Review Andheri–Evening and Koramangala–Evening for operational bottlenecks before reallocating resources.
- Examine Fruits & Vegetables order handling against Dairy & Bread as a benchmark; cause unknown.
- Monitor weekly compliance against the 80% target before scaling any intervention.

## Next Steps
- Cluster Operations Leads: review the three weakest cells by 11 December 2026.
- Category Operations Lead: investigate the category gap by 14 December 2026.
- Regional Operations Director: review findings and agree pilot actions by 16 December 2026.

## Limitations
All data is simulated and does not describe real Blinkit operations. Daily figures are noisy, with about 200 delivered orders per day. The data identifies performance gaps but does not establish their causes; cause unknown. Results may not generalise beyond this four-week period.