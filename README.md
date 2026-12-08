# Blinkit SLA Diagnostic Capstone

## 1. Project Overview

The Blinkit SLA Diagnostic Capstone is an end-to-end Data Analytics project designed to investigate delivery performance, identify SLA compliance gaps, and generate actionable operational insights.

The project uses Python, SQL, SQLite, and Microsoft Excel to transform delivery data into meaningful business intelligence.

## 2. Business Problem Statement

Delivery operations require consistent monitoring to maintain service-level commitments and customer satisfaction.

This project investigates:
- Overall delivery SLA compliance.
- Daily delivery performance trends.
- Category-wise SLA compliance.
- City and cluster-level performance.
- Time-band performance (Morning, Afternoon, Lunch, Evening).
- Low-performing operational segments requiring attention.

## 3. Tools & Technologies

| Technology | Application |
|---|---|
| Python | Data processing and automation |
| SQL | Data analysis and diagnostics |
| SQLite | Database management |
| Excel | Dashboard and visualization |
| Git & GitHub | Version control and project publishing |

## 4. Project Methodology

### Phase 1: Data Generation and Database
- Created a structured delivery dataset.
- Established SQLite database connectivity.
- Organized delivery and store-related information.

### Phase 2: SQL Analysis
Developed SQL queries covering:
- Foundational data analysis.
- Aggregations and joins.
- Operational segmentation.
- Daily performance trends.
- Cluster and time-band SLA ranking.

### Phase 3: Python Automation
Developed Python scripts to:
- Connect to SQLite.
- Execute SQL queries.
- Extract analytical results.
- Export five CSV reports.
- Automate Excel KPI reporting.

### Phase 4: Excel Dashboard
Created an analytical workbook containing:
1. KPI Summary
2. Focus Minutes
3. Heat Table
4. Cells
5. Cell Stats

The KPI Summary includes:
- Overall SLA compliance.
- First seven days versus last seven days comparison.
- SLA comparison chart.
- Executive business insights.

## 5. Key Business Findings

| KPI | Result |
|---|---:|
| Overall SLA Compliance | 79.01% |
| First 7 Days Compliance | 80.97% |
| Last 7 Days Compliance | 76.14% |
| Compliance Decline | 4.83 percentage points |

### Operational Findings

- Whitefield - Lunch recorded the lowest compliance at 42.63%.
- Andheri - Evening recorded 48.49% compliance.
- Thane - Morning recorded the highest compliance at 93.40%.
- Performance weakened during the final seven days compared with the first seven days.

## 6. Business Recommendations

1. Investigate operational bottlenecks in Whitefield during Lunch.
2. Review staffing and delivery capacity in Andheri during Evening.
3. Study best-performing operational practices in Thane during Morning.
4. Monitor daily SLA compliance to identify deteriorating trends early.
5. Introduce targeted operational improvements for low-performing cluster and time-band combinations.

## 7. Project Files

```text
Blinkit-SLA-Capstone/
|-- docs/
|-- 01_foundations.sql
|-- 02_aggregation_joins.sql
|-- 03_segments.sql
|-- 04_trend.sql
|-- ai_log.md
|-- blinkit_sla.db
|-- Blinkit_SLA_Analysis.xlsx
|-- generate_data.py
|-- run_sql.py
|-- export_data.py
|-- update_excel.py
|-- verify.sql
|-- category_compliance.csv
|-- cluster_band_cells.csv
|-- daily_compliance.csv
|-- focus_delivery_minutes.csv
|-- kpi_summary.csv
|-- README.md
```

## 8. How to Run the Project

### Prerequisites
- Python 3
- SQLite
- Microsoft Excel
- openpyxl

### Install dependency

```bash
python -m pip install openpyxl
```

### Execute project scripts

```bash
python generate_data.py
python run_sql.py
python export_data.py
python update_excel.py
```

Open `Blinkit_SLA_Analysis.xlsx` to review the analytical workbook and dashboard.

## 9. Key Learning Outcomes

- Writing SQL queries using joins, aggregations and window functions.
- Building and querying SQLite databases.
- Automating data extraction using Python.
- Exporting structured analytical reports.
- Developing Excel dashboards.
- Translating analytical findings into business recommendations.
- Managing project files and version control using GitHub.

## 10. Author

**Hemant Garg**

Data Analytics | SQL | Python | SQLite | Excel | GitHub

---

*Note: This is an independent educational capstone project and is not an official Blinkit operational report or representation of internal company data.*