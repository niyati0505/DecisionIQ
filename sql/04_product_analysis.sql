/*
==========================================================
Module: Product Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze product performance, category trends,
pricing, and freight costs.
==========================================================
*/

/*---------------------------------------------------------
Business Question 1:
Which products are sold the most?
---------------------------------------------------------*/

SELECT
    product_id,
    COUNT(*) AS total_units_sold
FROM order_items
GROUP BY product_id
ORDER BY total_units_sold DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 2:
Which product categories sell the most?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    COUNT(*) AS total_products_sold
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY total_products_sold DESC;

/*---------------------------------------------------------
Business Question 3:
Which product categories generate the highest sales value?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    ROUND(SUM(oi.price),2) AS total_sales
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY total_sales DESC;

/*---------------------------------------------------------
Business Question 4:
Which products generate the highest sales value?
---------------------------------------------------------*/

SELECT
    product_id,
    ROUND(SUM(price),2) AS total_sales
FROM order_items
GROUP BY product_id
ORDER BY total_sales DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 5:
Which are the most expensive products?
---------------------------------------------------------*/

SELECT
    product_id,
    MAX(price) AS highest_price
FROM order_items
GROUP BY product_id
ORDER BY highest_price DESC
LIMIT 20;

/*---------------------------------------------------------
Business Question 6:
Which categories have the highest average product price?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    ROUND(AVG(oi.price),2) AS average_price
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY average_price DESC;

/*---------------------------------------------------------
Business Question 7:
Which categories have the highest freight cost?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    ROUND(AVG(oi.freight_value),2) AS average_freight
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY average_freight DESC;

/*---------------------------------------------------------
Business Question 8:
Which categories have the highest number of distinct products?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    COUNT(DISTINCT p.product_id) AS total_products
FROM products p
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY total_products DESC;

/*---------------------------------------------------------
Business Question 9:
What is the average product weight by category?
---------------------------------------------------------*/

SELECT
    pct.product_category_name_english,
    ROUND(AVG(p.product_weight_g),2) AS avg_weight_grams
FROM products p
JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name
GROUP BY pct.product_category_name_english
ORDER BY avg_weight_grams DESC;

/*---------------------------------------------------------
Business Question 10:
Which products have never been sold?
---------------------------------------------------------*/

SELECT
    p.product_id
FROM products p
LEFT JOIN order_items oi
ON p.product_id = oi.product_id
WHERE oi.product_id IS NULL;