
# Blinkit Delivery SLA Diagnostic — Dashboard Specification

## 1. Dashboard Purpose

The dashboard analyses simulated delivery data for the period 5 October 2026 to 1 November 2026.

Its purpose is to help regional operations identify delivery SLA performance gaps by cluster, hour band and product category.

## 2. KPI Definition

- **KPI:** Sub-10-Minute Compliance
- **Rule:** Delivery time less than or equal to 10 minutes.
- **Denominator:** Delivered orders only.
- **Target:** 80%
- **Review frequency:** Weekly
- **Overall compliance:** 79.01%

## 3. Data Sources

| File | Purpose |
|---|---|
| daily_compliance.csv | Daily compliance trend |
| cluster_band_cells.csv | Cluster and hour-band performance |
| category_compliance.csv | Product category performance |
| kpi_summary.csv | Overall and weekly KPI figures |

## 4. Worksheet Specifications

### W1 — Daily Trend

- **Data source:** daily_compliance.csv
- **Chart type:** Line chart
- **Columns shelf:** order_date (continuous date)
- **Rows shelf:** compliance_pct
- **Marks type:** Line
- **Colour:** Single blue line
- **Labels:** No permanent data labels
- **Sort:** Chronological ascending by order_date
- **Filters:** None

**Annotations:**

1. Point annotation on the lowest day:
   - Date: 31 October 2026
   - Text: "Lowest daily compliance: 72.86%"

2. Area annotation over the final seven days:
   - Period: 26 October–1 November 2026
   - Text: "Final 7-day compliance: 76.14%"

**Key values:**
- First day (5 October): 76.50%
- Last day (1 November): 73.91%
- Lowest day (31 October): 72.86%
- First 7-day compliance: 80.97%
- Last 7-day compliance: 76.14%

### W2 — Cluster-Band Cells

- **Data source:** cluster_band_cells.csv
- **Chart type:** Horizontal bar chart
- **Columns shelf:** compliance_pct
- **Rows shelf:** cell_label
- **Marks type:** Bar
- **Colour:** Highlight the three bottleneck cells in red; all remaining cells in grey.
- **Labels:** Show compliance_pct on every bar.
- **Sort:** Ascending by compliance_pct (lowest first).
- **Filters:** City filter, allowing selection of Mumbai or Bengaluru.

**Highlighted bottleneck cells:**

1. Whitefield - Lunch: 42.63%
2. Andheri - Evening: 48.49%
3. Koramangala - Evening: 59.54%

**Interpretation:**

The three lowest-performing cluster-band combinations are below the 60% compliance level and require operational investigation.

### W3 — Worst N

- **Data source:** cluster_band_cells.csv
- **Chart type:** Horizontal bar chart
- **Columns shelf:** compliance_pct
- **Rows shelf:** cell_label
- **Marks type:** Bar
- **Colour:** Red for all displayed bars
- **Labels:** Show compliance_pct on every bar
- **Sort:** Ascending by compliance_pct (lowest first)

**Parameter:**
- Name: Worst N
- Data type: Integer
- Current value: 3
- Minimum value: 3
- Maximum value: 7
- Step size: 1

**Filter:**
- Apply a Top-and-Bottom filter using the Worst N parameter.
- Display the lowest N cells by compliance_pct.

**Values displayed:**

At N = 3:
1. Whitefield - Lunch: 42.63%
2. Andheri - Evening: 48.49%
3. Koramangala - Evening: 59.54%

At N = 5:
4. Powai - Evening: 74.26%
5. Thane - Evening: 78.45%

**Dashboard interaction:**
- W3 is excluded from the dashboard city filter.
- W2 bar selection filters W3 through a Filter Action.
- When Whitefield - Lunch is selected in W2, W3 displays only Whitefield - Lunch at 42.63%.

### W4 — Category Performance

- **Data source:** category_compliance.csv
- **Chart type:** Horizontal bar chart
- **Columns shelf:** compliance_pct
- **Rows shelf:** category
- **Marks type:** Bar
- **Colour:** Fruits & Vegetables highlighted in red; all other categories in grey.
- **Labels:** Show compliance_pct on every bar.
- **Sort:** Ascending by compliance_pct (lowest first).
- **Filters:** None.

**Values displayed:**

1. Fruits & Vegetables: 62.40%
2. Household Items: 81.63%
3. Snacks & Beverages: 83.56%
4. Personal Care: 84.57%
5. Dairy & Bread: 84.74%

**Interpretation:**

Fruits & Vegetables has the lowest category compliance at 62.40%, making it a priority for further investigation. The available data does not establish the cause.

### W5 — Big Numbers

- **Data source:** kpi_summary.csv
- **Chart type:** Three big-number KPI views
- **Columns shelf:** None
- **Rows shelf:** None
- **Marks type:** Text
- **Colour:** Dark blue text on a white background
- **Labels:** Large, bold percentage values
- **Filters:** None
- **Sorting:** Not applicable

**Three KPI values displayed:**

1. Overall compliance: 79.01%
2. First 7 days compliance: 80.97%
3. Last 7 days compliance: 76.14%

**Interpretation:**

Overall compliance is 79.01%, slightly below the 80% target. The first-seven-day result was 80.97%, while the last-seven-day result declined to 76.14%.

## 5. Dashboard Assembly

**Dashboard title:**
Blinkit Delivery SLA Diagnostic — Cluster & Hour Performance

**Dashboard size:**
1200 × 768 pixels (fixed size)

**Worksheet arrangement:**

1. W5 — Big Numbers: top row, displaying the three KPI values.
2. W1 — Daily Trend: upper-left section.
3. W2 — Cluster-Band Cells: centre section.
4. W3 — Worst N: right section.
5. W4 — Category Performance: bottom section.

**Dashboard filter:**

- Filter: city
- Source worksheet: W2 — Cluster-Band Cells
- Applied to: W2 only
- Available selections: Mumbai and Bengaluru

**Filter exclusions:**

The city filter must not affect:
- W1 — Daily Trend
- W3 — Worst N
- W4 — Category Performance
- W5 — Big Numbers

W3 is excluded because its purpose is to show the lowest N cells across the complete dataset, not a city-filtered subset.

**Interactive filter action:**

- Source worksheet: W2
- Target worksheet: W3
- Action: Filter
- Run action on: Select
- Clearing selection: Show all values

When the Whitefield - Lunch bar is selected in W2, W3 displays only Whitefield - Lunch at 42.63%.

**Dashboard purpose:**

The dashboard combines overall KPI performance, daily trends, cluster-band bottlenecks and category performance to support weekly operational decisions.
## 6. Five-Point Story

1. **Overall SLA is slightly below target.** The overall Sub-10-Minute Compliance is 79.01%, just below the 80% target. Evidence: W5 — Big Numbers.

2. **Daily performance weakened towards the end of the period.** Compliance declined from 80.97% in the first seven days to 76.14% in the final seven days. Evidence: W1 — Daily Trend. Annotation: “Final 7-day compliance: 76.14%”.

3. **Whitefield–Lunch is the weakest cluster-band cell.** Its compliance is 42.63%, making it the highest-priority cell for investigation. Evidence: W2 — Cluster-Band Cells and W3 — Worst N.

4. **Andheri–Evening and Koramangala–Evening are also major bottlenecks.** Their compliance is 48.49% and 59.54%, respectively. Evidence: W2 — Cluster-Band Cells and W3 — Worst N.

5. **Fruits & Vegetables has the lowest category compliance.** Its compliance is 62.40%, compared with 84.74% for Dairy & Bread. Evidence: W4 — Category Performance. The underlying cause is not established by the available data.