/*
Module: Sales Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze sales performance over time, across locations,
and product categories.
*/

/*How has revenue changed month by month? */
SELECT
    DATE_TRUNC('month', o.order_purchase_timestamp) AS month,
    ROUND(SUM(op.payment_value),2) AS monthly_revenue
FROM orders o
JOIN order_payments op
ON o.order_id = op.order_id
GROUP BY DATE_TRUNC('month', o.order_purchase_timestamp)
ORDER BY month;

/*Which month generated the highest revenue?*/
SELECT
    TO_CHAR(o.order_purchase_timestamp,'Month YYYY') AS month,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM orders o
JOIN order_payments op
ON o.order_id=op.order_id
GROUP BY month
ORDER BY revenue DESC;

/* Which state generated the highest revenue?*/
SELECT
    c.customer_state,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
JOIN order_payments op
ON o.order_id=op.order_id
GROUP BY c.customer_state
ORDER BY revenue DESC;

/* Which cities placed the most orders? */
SELECT
    c.customer_city,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id=o.customer_id
GROUP BY c.customer_city
ORDER BY total_orders DESC
LIMIT 20;

/* Which product categories generated the highest revenue? */
SELECT
    pct.product_category_name_english,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
JOIN product_category_translation pct
ON p.product_category_name=pct.product_category_name
JOIN order_payments op
ON oi.order_id=op.order_id
GROUP BY pct.product_category_name_english
ORDER BY revenue DESC;

/* Which product categories sold the most products? */
SELECT
    pct.product_category_name_english,
    COUNT(*) AS total_products_sold
FROM order_items oi
JOIN products p
ON oi.product_id=p.product_id
JOIN product_category_translation pct
ON p.product_category_name=pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY total_products_sold DESC;

/* What is the average payment value by payment type? */
SELECT
    payment_type,
    ROUND(AVG(payment_value),2) AS average_payment
FROM order_payments
GROUP BY payment_type
ORDER BY average_payment DESC;

/* What percentage of total revenue does each payment type contribute? */
SELECT
    payment_type,
    ROUND(
        SUM(payment_value) * 100.0 /
        (SELECT SUM(payment_value) FROM order_payments),2
    ) AS revenue_percentage
FROM order_payments
GROUP BY payment_type
ORDER BY revenue_percentage DESC;

/* What are the yearly sales? */
SELECT
    EXTRACT(YEAR FROM o.order_purchase_timestamp) AS year,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM orders o
JOIN order_payments op
ON o.order_id=op.order_id
GROUP BY year
ORDER BY year;

/* Which day of the week has the highest sales? */
SELECT
    TO_CHAR(o.order_purchase_timestamp,'Day') AS weekday,
    ROUND(SUM(op.payment_value),2) AS revenue
FROM orders o
JOIN order_payments op
ON o.order_id=op.order_id
GROUP BY weekday
ORDER BY revenue DESC;