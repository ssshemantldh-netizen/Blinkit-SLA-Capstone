
import sqlite3
import csv

conn = sqlite3.connect("blinkit_sla.db")
cur = conn.cursor()

print("Database connected successfully!")

# EXPORT 1: Cluster + Hour Band Cells
query1 = """
WITH cell_summary AS (
    SELECT
        d.city,
        d.cluster,
        h.band,
        d.cluster || ' - ' || h.band AS cell_label,
        COUNT(o.delivery_minutes) AS delivered_orders,
        SUM(o.within_sla) AS within_sla_orders,
        ROUND(
            SUM(o.within_sla) * 100.0 /
            COUNT(o.delivery_minutes), 2
        ) AS compliance_pct,
        ROUND(AVG(o.delivery_minutes), 2) AS avg_minutes
    FROM orders o
    INNER JOIN dark_stores d
        ON o.store_id = d.store_id
    INNER JOIN hour_bands h
        ON STRFTIME('%H', o.order_ts) = h.hour_text
    WHERE o.status = 'Delivered'
    GROUP BY d.city, d.cluster, h.band
    HAVING COUNT(o.delivery_minutes) >= 150
)
SELECT
    city, cluster, band, cell_label,
    delivered_orders, within_sla_orders,
    compliance_pct, avg_minutes,
    RANK() OVER (ORDER BY compliance_pct ASC) AS rank_overall
FROM cell_summary
ORDER BY rank_overall ASC;
"""

cur.execute(query1)
rows = cur.fetchall()
columns = [description[0] for description in cur.description]

with open("cluster_band_cells.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("cluster_band_cells.csv exported:", len(rows), "rows")


# EXPORT 2: Daily Compliance
query2 = """
SELECT
    order_date,
    COUNT(delivery_minutes) AS delivered_orders,
    ROUND(
        SUM(within_sla) * 100.0 /
        COUNT(delivery_minutes), 2
    ) AS compliance_pct
FROM orders
GROUP BY order_date
ORDER BY order_date ASC;
"""

cur.execute(query2)
rows = cur.fetchall()
columns = [description[0] for description in cur.description]

with open("daily_compliance.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("daily_compliance.csv exported:", len(rows), "rows")
# EXPORT 3: Category Compliance

query3 = """
SELECT
    category,
    COUNT(delivery_minutes) AS delivered_orders,
    ROUND(
        SUM(within_sla) * 100.0 /
        COUNT(delivery_minutes), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY category
ORDER BY compliance_pct ASC;
"""

cur.execute(query3)
rows = cur.fetchall()
columns = [description[0] for description in cur.description]

with open("category_compliance.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("category_compliance.csv exported:", len(rows), "rows")
# EXPORT 4: KPI Summary

query4 = """
WITH daily AS (
    SELECT
        order_date,
        COUNT(delivery_minutes) AS delivered_orders,
        SUM(within_sla) AS within_sla_orders
    FROM orders
    WHERE status = 'Delivered'
    GROUP BY order_date
),
ranked_days AS (
    SELECT
        *,
        ROW_NUMBER() OVER (ORDER BY order_date ASC) AS day_num
    FROM daily
)
SELECT
    ROUND(
        SUM(within_sla_orders) * 100.0 /
        SUM(delivered_orders), 2
    ) AS overall_compliance_pct,

    ROUND(
        SUM(CASE WHEN day_num <= 7
            THEN within_sla_orders ELSE 0 END) * 100.0 /
        SUM(CASE WHEN day_num <= 7
            THEN delivered_orders ELSE 0 END), 2
    ) AS first_7_days_pct,

    ROUND(
        SUM(CASE WHEN day_num > 21
            THEN within_sla_orders ELSE 0 END) * 100.0 /
        SUM(CASE WHEN day_num > 21
            THEN delivered_orders ELSE 0 END), 2
    ) AS last_7_days_pct

FROM ranked_days;
"""

cur.execute(query4)
rows = cur.fetchall()
columns = [description[0] for description in cur.description]

with open("kpi_summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("kpi_summary.csv exported:", len(rows), "rows")
# EXPORT 5: Focus Delivery Minutes

query5 = """
SELECT
    o.order_id,
    d.city,
    d.cluster,
    h.band,
    o.delivery_minutes
FROM orders o
INNER JOIN dark_stores d
    ON o.store_id = d.store_id
INNER JOIN hour_bands h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
WHERE o.status = 'Delivered'
AND (
    (d.cluster = 'Whitefield' AND h.band = 'Lunch')
    OR
    (d.cluster = 'Andheri' AND h.band = 'Evening')
    OR
    (d.cluster = 'Thane' AND h.band = 'Morning')
)
ORDER BY d.cluster, h.band, o.order_id;
"""
cur.execute(query5)
rows = cur.fetchall()
columns = [description[0] for description in cur.description]

with open("focus_delivery_minutes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(rows)

print("focus_delivery_minutes.csv exported:", len(rows), "rows")
conn.close()

print("Two exports completed!")
