/*
==========================================================
Module: Delivery Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze delivery performance, shipping efficiency,
delivery delays, and freight costs.
==========================================================
*/

/*---------------------------------------------------------
Business Question 1:
What is the average delivery time?
---------------------------------------------------------*/

SELECT
    ROUND(
        AVG(order_delivered_customer_date - order_purchase_timestamp),
        2
    ) AS average_delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL;

/*---------------------------------------------------------
Business Question 2:
Which orders took the longest to deliver?
---------------------------------------------------------*/

SELECT
    order_id,
    customer_id,
    (order_delivered_customer_date - order_purchase_timestamp) AS delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL
ORDER BY delivery_days DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 3:
Which orders were delivered the fastest?
---------------------------------------------------------*/

SELECT
    order_id,
    customer_id,
    (order_delivered_customer_date - order_purchase_timestamp) AS delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL
ORDER BY delivery_days ASC
LIMIT 20;

/*---------------------------------------------------------
Business Question 4:
How many orders were delivered on or before the estimated
delivery date?
---------------------------------------------------------*/

SELECT
    COUNT(*) AS on_time_deliveries
FROM orders
WHERE order_delivered_customer_date <= order_estimated_delivery_date;

/*---------------------------------------------------------
Business Question 5:
How many orders were delivered after the estimated
delivery date?
---------------------------------------------------------*/

SELECT
    COUNT(*) AS late_deliveries
FROM orders
WHERE order_delivered_customer_date > order_estimated_delivery_date;

/*---------------------------------------------------------
Business Question 6:
Which states receive the highest number of orders?
---------------------------------------------------------*/

SELECT
    c.customer_state,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_state
ORDER BY total_orders DESC;

/*---------------------------------------------------------
Business Question 7:
Which cities receive the highest number of orders?
---------------------------------------------------------*/

SELECT
    c.customer_city,
    COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_city
ORDER BY total_orders DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 8:
What is the average freight cost?
---------------------------------------------------------*/

SELECT
    ROUND(AVG(freight_value),2) AS average_freight_cost
FROM order_items;

/*---------------------------------------------------------
Business Question 9:
Which states generate the highest freight cost?
---------------------------------------------------------*/

SELECT
    c.customer_state,
    ROUND(SUM(oi.freight_value),2) AS total_freight
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
GROUP BY c.customer_state
ORDER BY total_freight DESC;

/*---------------------------------------------------------
Business Question 10:
What is the average estimated delivery time?
---------------------------------------------------------*/

SELECT
    ROUND(
        AVG(order_estimated_delivery_date - order_purchase_timestamp),
        2
    ) AS average_estimated_delivery_days
FROM orders
WHERE order_estimated_delivery_date IS NOT NULL;

