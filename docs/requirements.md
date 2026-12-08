Stakeholder	        action
Operations Director	Conduct weekly reviews and obtain decisions
Dark Store Managers	Share cluster-level performance reports
Rider Fleet Lead	Discuss rider allocation and staffing
Finance Team	Provide cost and resource impact
Data Team	Validate SQL calculations and KPI accuracy
Category Team	Discuss promotional restrictions
Customers	Monitor customer complaints and feedback



The Regional Operations Director initially requested
a real-time dashboard displaying every late order
across all stores.

After understanding the business requirements, her
actual need is to identify underperforming dark-store
clusters, operating hours and product categories
affecting delivery performance in Mumbai and Bengaluru.

She requires a weekly performance review to support
decisions regarding rider allocation, staffing and
new-customer promotions.

I will build a weekly delivery SLA diagnostic solution
using SQL analysis, spreadsheet statistics and a
dashboard specification.

## 3. Ask - Need - Build

| Ask | Need | Build |
|---|---|---|
| Real-time dashboard of every late order | Identify problem clusters for weekly decisions | Weekly cluster-wise SLA dashboard |
| More riders across all stores | Identify where additional riders are needed | Cluster and hour-band compliance analysis |
| List every late order | Understand delivery bottlenecks | SQL segmentation and statistical analysis |

### Business Need Statement

The Regional Operations Director needs to review
delivery SLA compliance by dark-store cluster,
hour band and product category on a weekly basis
so that she can identify operational bottlenecks,
optimise rider and staffing allocation, and achieve
at least 80% compliance within 10 minutes in every
cluster and hour band.

### KPI Boundary Note

The SLA rule uses delivery_minutes <= 10 rather than
delivery_minutes < 10.

An order delivered in exactly 10 minutes is considered
on time because it meets the promised delivery time.

Using the <= 10 rule, overall compliance is 79.01%,
whereas using the < 10 rule, compliance is 57.75%.

This difference of 21.26 percentage points demonstrates
the importance of establishing a consistent KPI definition.

The <= 10 rule will be used throughout this project.

## 4. KPI Definition

### KPI Name
Sub-10-Minute Compliance

### Definition
Percentage of delivered orders completed within
10 minutes of order placement.

### Question Answered
Are delivered orders meeting Blinkit's 10-minute
delivery promise across every cluster and hour band?

### Formula
(Number of delivered orders with delivery_minutes
<= 10 / Total delivered orders) * 100

Cancelled orders are excluded from the calculation
because they do not have a delivery time.

### Counted On
Delivered orders only.

### Date Used
order_date.

### Cut By
City, dark-store cluster, hour band and product category.

### Target
At least 80% compliance in every cluster
and every hour band.

### Deadline
End of the next quarter.

### Starting Point
79.01% overall compliance under the <= 10 minute rule.
To be independently verified in Part B.

### Owner
Regional Operations Director.

### Source
orders table in blinkit_sla.db.

### KPI Boundary Note

The SLA rule uses delivery_minutes <= 10 rather
than delivery_minutes < 10.

An order delivered in exactly 10 minutes is
considered on time because it meets the promised
delivery time.

Using the <= 10 rule, overall compliance is 79.01%,
whereas using the < 10 rule, compliance is 57.75%.

This difference of 21.26 percentage points
demonstrates the importance of establishing a
consistent KPI definition.

The <= 10 rule will be used throughout this project.
## 5. Decision Log

| Date | Decision | Roles Agreed | Why It Matters |
|---|---|---|---|
| 22-Nov-2026 | A delivered order with delivery_minutes <= 10 will be classified as on time. | Analyst and Regional Operations Director – confirmation pending | Ensures consistent SLA calculation across SQL, Excel and dashboard reporting. |
| 22-Nov-2026 | Delivery performance will be reviewed weekly by dark-store cluster and hour band. | Regional Operations Director and Operations Team – confirmation pending | Helps identify specific locations and hours requiring additional riders or staff. |

Note: These are proposed project decisions. Stakeholder approval must be confirmed before recording them as formally agreed.

## 6. Out of Scope

1. **Real-time dashboard refresh:** The director has confirmed that weekly reporting is sufficient for operational reviews.

2. **Live rider dispatch and route optimisation:** This project diagnoses delivery performance and does not implement operational dispatch systems.

3. **Integration with actual Blinkit production systems:** The project uses simulated data created specifically for this exercise.

4. **Individual customer order intervention:** The project focuses on identifying performance trends at cluster, hour-band and category levels rather than managing individual live orders.

## 7. Project Scope Summary

### In Scope

- Stakeholder identification and requirements gathering.
- Definition of Sub-10-Minute Compliance.
- Python-based simulated data generation.
- SQLite database creation and SQL analysis.
- Cluster, hour-band and category performance analysis.
- Statistical analysis using Excel.
- Tableau dashboard specification.
- Management report and business recommendations.

### Out of Scope

- Real-time operational monitoring.
- Live rider allocation and dispatch.
- Production system integration.
- Individual customer order management.