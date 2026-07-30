/*
==========================================================
Module: Customer Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze customer behavior, purchasing patterns,
customer distribution, and customer value.
==========================================================
*/

/*
How many unique customers does the marketplace have?*/

SELECT
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers;

/*---------------------------------------------------------
Business Question 2:
Which states have the highest number of customers?
---------------------------------------------------------*/

SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers
GROUP BY customer_state
ORDER BY total_customers DESC;

/*---------------------------------------------------------
Business Question 3:
Which cities have the highest number of customers?
---------------------------------------------------------*/

SELECT
    customer_city,
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers
GROUP BY customer_city
ORDER BY total_customers DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 4:
Which customers have placed the most orders?
---------------------------------------------------------*/

SELECT
    c.customer_unique_id,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_unique_id
ORDER BY total_orders DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 5:
What is the average number of orders per customer?
---------------------------------------------------------*/

SELECT
    ROUND(
        COUNT(o.order_id)::NUMERIC /
        COUNT(DISTINCT c.customer_unique_id),
        2
    ) AS avg_orders_per_customer
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id;

/*---------------------------------------------------------
Business Question 6:
Which customers have spent the most money?
---------------------------------------------------------*/

SELECT
    c.customer_unique_id,
    ROUND(SUM(op.payment_value),2) AS total_spent
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_payments op
ON o.order_id = op.order_id
GROUP BY c.customer_unique_id
ORDER BY total_spent DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 7:
How many new customers joined each month?
---------------------------------------------------------*/

SELECT
    DATE_TRUNC('month', MIN(o.order_purchase_timestamp)) AS first_purchase_month,
    COUNT(DISTINCT c.customer_unique_id) AS new_customers
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_unique_id
ORDER BY first_purchase_month;

/*---------------------------------------------------------
Business Question 8:
Which states generate the highest customer spending?
---------------------------------------------------------*/

SELECT
    c.customer_state,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_payments op
ON o.order_id = op.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC;

/*---------------------------------------------------------
Business Question 9:
Which cities generate the highest customer spending?
---------------------------------------------------------*/

SELECT
    c.customer_city,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_payments op
ON o.order_id = op.order_id
GROUP BY c.customer_city
ORDER BY revenue DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 10:
Which customers placed only one order?
---------------------------------------------------------*/

SELECT
    c.customer_unique_id,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_unique_id
HAVING COUNT(o.order_id) = 1
ORDER BY total_orders;