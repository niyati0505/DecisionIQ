/*
Module: Business Overview
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze overall business performance using key business KPIs.
*/

/*how much money has the company generated*/
SELECT
    ROUND(SUM(payment_value), 2) AS total_revenue
FROM order_payments;

/*how many orders have been placed */
SELECT
    COUNT(*) AS total_orders
FROM orders;

/*How many different customers purchased?*/
SELECT
    COUNT(DISTINCT customer_unique_id) AS total_customers
FROM customers;

/* total sellers*/
SELECT
    COUNT(*) AS total_sellers
FROM sellers;

/* total products*/
SELECT
    COUNT(*) AS total_products
FROM products;

/* Average Order Value- how much customers spend on average per order.*/
SELECT
    ROUND(AVG(order_total), 2) AS average_order_value
FROM (
    SELECT
        order_id,
        SUM(payment_value) AS order_total
    FROM order_payments
    GROUP BY order_id
) AS order_totals;

/* How many orders are delivered, canceled, unavailable, etc.? */
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

/* Which payment method generates the most revenue? */
SELECT
    payment_type,
    ROUND(SUM(payment_value),2) AS revenue
FROM order_payments
GROUP BY payment_type
ORDER BY revenue DESC;

