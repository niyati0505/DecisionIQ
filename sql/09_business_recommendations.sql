/*
==========================================================
Module : Business Recommendations
Project : DecisionIQ
Author  : Niyati Seth

Objective:
Generate actionable business recommendations using SQL.
These queries simulate real-world business scenarios that
help management make strategic decisions.

==========================================================
*/

/*==========================================================
1. Which states generate the highest revenue?
Business Recommendation:
Increase marketing investment in these states.
==========================================================*/

SELECT

    c.customer_state,

    ROUND(SUM(op.payment_value),2) AS total_revenue,

    COUNT(DISTINCT o.order_id) AS total_orders

FROM customers c

JOIN orders o
ON c.customer_id=o.customer_id

JOIN order_payments op
ON o.order_id=op.order_id

GROUP BY c.customer_state

ORDER BY total_revenue DESC;

/*==========================================================
2. Which states have low revenue?
Business Recommendation:
Improve marketing and seller presence.
==========================================================*/

SELECT

    c.customer_state,

    ROUND(SUM(op.payment_value),2) AS revenue

FROM customers c

JOIN orders o
ON c.customer_id=o.customer_id

JOIN order_payments op
ON o.order_id=op.order_id

GROUP BY c.customer_state

ORDER BY revenue ASC

LIMIT 10;


/*==========================================================
3. Which categories have high freight costs?
Business Recommendation:
Optimize shipping or warehouse placement.
==========================================================*/

SELECT

    p.product_category_name,

    ROUND(AVG(oi.freight_value),2) AS average_freight,

    ROUND(SUM(oi.freight_value),2) AS total_freight

FROM products p

JOIN order_items oi

ON p.product_id=oi.product_id

GROUP BY p.product_category_name

ORDER BY average_freight DESC

LIMIT 15;

/*==========================================================
4. High Revenue Categories with Low Ratings
Business Recommendation:
Improve product quality and customer support.
==========================================================*/

SELECT

    p.product_category_name,

    ROUND(SUM(oi.price),2) AS revenue,

    ROUND(AVG(r.review_score),2) AS average_rating

FROM products p

JOIN order_items oi
ON p.product_id=oi.product_id

JOIN order_reviews r
ON oi.order_id=r.order_id

GROUP BY p.product_category_name

HAVING COUNT(*)>=30

ORDER BY revenue DESC;

/*==========================================================
5. Sellers Needing Improvement
Business Recommendation:
Provide seller training or quality audits.
==========================================================*/

SELECT

    oi.seller_id,

    ROUND(AVG(r.review_score),2) AS average_rating,

    COUNT(*) AS total_reviews

FROM order_items oi

JOIN order_reviews r

ON oi.order_id=r.order_id

GROUP BY oi.seller_id

HAVING COUNT(*)>=20

ORDER BY average_rating ASC

LIMIT 20;

/*==========================================================
6. Premium Customers
Business Recommendation:
Launch loyalty and retention programs.
==========================================================*/

WITH customer_sales AS
(
SELECT

c.customer_unique_id,

ROUND(SUM(op.payment_value),2) total_spent

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY c.customer_unique_id
)

SELECT *

FROM customer_sales

WHERE total_spent>=1000

ORDER BY total_spent DESC;

/*==========================================================
7. One-Time Customers
Business Recommendation:
Target with remarketing campaigns.
==========================================================*/

SELECT

c.customer_unique_id,

COUNT(o.order_id) total_orders

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

GROUP BY c.customer_unique_id

HAVING COUNT(o.order_id)=1;

/*==========================================================
8. Payment Method Performance
Business Recommendation:
Promote the highest revenue payment methods.
==========================================================*/

SELECT

payment_type,

COUNT(*) total_transactions,

ROUND(SUM(payment_value),2) revenue,

ROUND(AVG(payment_value),2) average_payment

FROM order_payments

GROUP BY payment_type

ORDER BY revenue DESC;

/*==========================================================
9. Monthly Revenue Trend
Business Recommendation:
Plan inventory and promotions based on seasonality.
==========================================================*/

SELECT

DATE_TRUNC('month',o.order_purchase_timestamp) AS month,

ROUND(SUM(op.payment_value),2) revenue

FROM orders o

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY month

ORDER BY month;


/*==========================================================
10. Cities with High Order Volume
Business Recommendation:
Open regional warehouses or expand logistics.
==========================================================*/

SELECT

c.customer_city,

c.customer_state,

COUNT(DISTINCT o.order_id) total_orders,

ROUND(SUM(op.payment_value),2) revenue

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY

c.customer_city,

c.customer_state

ORDER BY total_orders DESC

LIMIT 20;

