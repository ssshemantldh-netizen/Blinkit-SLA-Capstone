
-- Check 1: Total number of stores
SELECT COUNT(*) AS total_stores
FROM dark_stores;

-- Check 2: Total number of operating hours
SELECT COUNT(*) AS total_hour_bands
FROM hour_bands;

-- Check 3: Total number of orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Check 4: Orders by status
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status;
