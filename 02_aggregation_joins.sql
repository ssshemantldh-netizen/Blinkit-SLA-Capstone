
-- A1. Overall compliance using the <= 10 minute rule
SELECT
    ROUND(
        SUM(within_sla) * 100.0 / COUNT(delivery_minutes), 2
    ) AS overall_compliance_pct
FROM orders;


-- A2. Overall compliance using the strict < 10 minute rule
SELECT
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(delivery_minutes) FROM orders), 2
    ) AS strict_under_10_pct
FROM orders
WHERE delivery_minutes < 10;


-- B1. Compliance by city
SELECT
    d.city,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders o
INNER JOIN dark_stores d
    ON o.store_id = d.store_id
GROUP BY d.city
ORDER BY d.city;


-- B2. Compliance by cluster
SELECT
    d.cluster,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders o
INNER JOIN dark_stores d
    ON o.store_id = d.store_id
GROUP BY d.cluster
ORDER BY compliance_pct ASC;


-- C. Compliance by hour band
SELECT
    h.band,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders o
INNER JOIN hour_bands h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
GROUP BY h.band
ORDER BY compliance_pct ASC;


-- D. Compliance by category
-- Keep only categories with more than 1000 delivered orders
SELECT
    category,
    COUNT(delivery_minutes) AS delivered_orders,
    ROUND(
        SUM(within_sla) * 100.0 /
        COUNT(delivery_minutes), 2
    ) AS compliance_pct
FROM orders
GROUP BY category
HAVING COUNT(delivery_minutes) > 1000
ORDER BY compliance_pct ASC;


-- E. Orders handled by each store
-- LEFT JOIN keeps stores even when they have zero orders
SELECT
    d.store_name,
    COUNT(o.order_id) AS orders_handled
FROM dark_stores d
LEFT JOIN orders o
    ON d.store_id = o.store_id
GROUP BY d.store_id, d.store_name
ORDER BY orders_handled ASC, d.store_id ASC;
