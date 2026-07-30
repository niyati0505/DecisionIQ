/*
==========================================================
Module: Seller Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze seller performance, revenue contribution,
sales volume, and geographical distribution.
==========================================================
*/

/*---------------------------------------------------------
Business Question 1:
Which sellers generated the highest revenue?
---------------------------------------------------------*/

SELECT
    seller_id,
    ROUND(SUM(price),2) AS total_revenue
FROM order_items
GROUP BY seller_id
ORDER BY total_revenue DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 2:
Which sellers sold the highest number of products?
---------------------------------------------------------*/

SELECT
    seller_id,
    COUNT(*) AS total_products_sold
FROM order_items
GROUP BY seller_id
ORDER BY total_products_sold DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 3:
Which sellers received the highest number of orders?
---------------------------------------------------------*/

SELECT
    seller_id,
    COUNT(DISTINCT order_id) AS total_orders
FROM order_items
GROUP BY seller_id
ORDER BY total_orders DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 4:
What is the average revenue earned per seller?
---------------------------------------------------------*/

SELECT
    ROUND(AVG(total_revenue),2) AS average_seller_revenue
FROM (
    SELECT
        seller_id,
        SUM(price) AS total_revenue
    FROM order_items
    GROUP BY seller_id
) seller_revenue;

/*---------------------------------------------------------
Business Question 5:
Which states have the highest number of sellers?
---------------------------------------------------------*/

SELECT
    seller_state,
    COUNT(*) AS total_sellers
FROM sellers
GROUP BY seller_state
ORDER BY total_sellers DESC;

/*---------------------------------------------------------
Business Question 6:
Which cities have the highest number of sellers?
---------------------------------------------------------*/

SELECT
    seller_city,
    COUNT(*) AS total_sellers
FROM sellers
GROUP BY seller_city
ORDER BY total_sellers DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 7:
Which sellers charge the highest average freight cost?
---------------------------------------------------------*/

SELECT
    seller_id,
    ROUND(AVG(freight_value),2) AS average_freight
FROM order_items
GROUP BY seller_id
ORDER BY average_freight DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 8:
Which sellers offer the highest average product price?
---------------------------------------------------------*/

SELECT
    seller_id,
    ROUND(AVG(price),2) AS average_product_price
FROM order_items
GROUP BY seller_id
ORDER BY average_product_price DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 9:
Rank sellers by total revenue.
---------------------------------------------------------*/

SELECT
    seller_id,
    ROUND(SUM(price),2) AS total_revenue,
    RANK() OVER (
        ORDER BY SUM(price) DESC
    ) AS seller_rank
FROM order_items
GROUP BY seller_id
ORDER BY seller_rank;

/*---------------------------------------------------------
Business Question 10:
Top 10 sellers contributing the highest revenue.
---------------------------------------------------------*/

SELECT
    seller_id,
    ROUND(SUM(price),2) AS total_revenue
FROM order_items
GROUP BY seller_id
ORDER BY total_revenue DESC
LIMIT 10;
