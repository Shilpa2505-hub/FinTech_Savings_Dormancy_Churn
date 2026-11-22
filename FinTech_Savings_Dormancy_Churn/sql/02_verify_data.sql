-- FinTech Customer Churn Project
-- Data verification queries

USE fintech_churn_db;

-- 1. Check total number of records
SELECT COUNT(*) AS total_customers
FROM customer_churn_data;

-- 2. Check churn distribution
SELECT churn_90d, COUNT(*) AS customer_count,
       ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customer_churn_data), 2) AS percentage
FROM customer_churn_data
GROUP BY churn_90d;

-- 3. Check missing age values
SELECT COUNT(*) AS missing_age_count
FROM customer_churn_data
WHERE age IS NULL;

-- 4. Check duplicate customer IDs
SELECT customer_id, COUNT(*) AS occurrences
FROM customer_churn_data
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- 5. Preview customer records
SELECT *
FROM customer_churn_data
LIMIT 10;