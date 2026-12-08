
-- A. WHERE: Stores in Mumbai
SELECT *
FROM dark_stores
WHERE city = 'Mumbai';


-- B. DISTINCT: List of unique clusters
SELECT DISTINCT cluster
FROM dark_stores
ORDER BY cluster;


-- C. LIKE: Store names starting with Powai
SELECT *
FROM dark_stores
WHERE store_name LIKE 'Powai%';


-- D. ORDER BY + LIMIT: Five slowest orders
SELECT order_id, delivery_minutes
FROM orders
WHERE status = 'Delivered'
ORDER BY delivery_minutes DESC, order_id ASC
LIMIT 5;


-- E. BETWEEN: Delivered orders taking 11 to 15 minutes
SELECT *
FROM orders
WHERE status = 'Delivered'
AND delivery_minutes BETWEEN 11 AND 15;


-- F. IS NULL: Orders without delivery time
SELECT *
FROM orders
WHERE delivery_minutes IS NULL;


-- G. Alias: Minutes over the SLA
SELECT
    order_id,
    delivery_minutes,
    delivery_minutes - 10 AS minutes_over_sla
FROM orders
WHERE status = 'Delivered';
