/*
==========================================================
Project : DecisionIQ
Author  : Niyati Seth

File    : views.sql

Description:
This file contains reusable SQL Views used for:

• Power BI Dashboards
• Python Analytics
• Streamlit Dashboard
• Business Intelligence Reporting

==========================================================
*/

/*==========================================================
VIEW 1 : SALES DETAILS
==========================================================*/

CREATE VIEW public.vw_sales_details AS
SELECT
    o.order_id,
    o.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,

    oi.product_id,
    p.product_category_name,

    oi.seller_id,
    s.seller_city,
    s.seller_state,

    o.order_status,
    o.order_purchase_timestamp,

    oi.price,
    oi.freight_value,

    op.payment_type,
    op.payment_value,

    r.review_score

FROM orders o

JOIN customers c
ON o.customer_id = c.customer_id

JOIN order_items oi
ON o.order_id = oi.order_id

JOIN sellers s
ON oi.seller_id = s.seller_id

JOIN products p
ON oi.product_id = p.product_id

LEFT JOIN order_payments op
ON o.order_id = op.order_id

LEFT JOIN order_reviews r
ON o.order_id = r.order_id;

/*==========================================================
VIEW 2 : CUSTOMER SUMMARY
==========================================================*/

CREATE VIEW public.vw_customer_summary AS

SELECT

    c.customer_unique_id,
    c.customer_id,
    c.customer_city,
    c.customer_state,

    COUNT(DISTINCT o.order_id) AS total_orders,

    COALESCE(SUM(op.payment_value),0) AS total_spent,

    ROUND(AVG(op.payment_value),2) AS average_order_value,

    MIN(o.order_purchase_timestamp) AS first_order,

    MAX(o.order_purchase_timestamp) AS latest_order

FROM customers c

LEFT JOIN orders o
ON c.customer_id=o.customer_id

LEFT JOIN order_payments op
ON o.order_id=op.order_id

GROUP BY

c.customer_unique_id,
c.customer_id,
c.customer_city,
c.customer_state;

/*==========================================================
VIEW 3 : SELLER SUMMARY
==========================================================*/

CREATE VIEW public.vw_seller_summary AS

SELECT

    s.seller_id,
    s.seller_city,
    s.seller_state,

    COUNT(oi.product_id) AS total_products_sold,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    SUM(oi.price) AS total_revenue,

    ROUND(AVG(oi.price),2) AS average_product_price,

    ROUND(AVG(oi.freight_value),2) AS average_freight

FROM sellers s

LEFT JOIN order_items oi

ON s.seller_id=oi.seller_id

GROUP BY

s.seller_id,
s.seller_city,
s.seller_state;

/*==========================================================
VIEW 4 : PRODUCT SUMMARY
==========================================================*/

CREATE OR REPLACE VIEW public.vw_product_summary AS

SELECT

    p.product_id,

    pct.product_category_name_english AS product_category,

    COUNT(oi.order_item_id) AS quantity_sold,

    COALESCE(SUM(oi.price), 0) AS total_sales,

    ROUND(COALESCE(AVG(oi.price), 0), 2) AS average_price,

    ROUND(COALESCE(AVG(oi.freight_value), 0), 2) AS average_freight,

    ROUND(COALESCE(AVG(r.review_score), 0), 2) AS average_review_score

FROM products p

LEFT JOIN product_category_translation pct
ON p.product_category_name = pct.product_category_name

LEFT JOIN order_items oi
ON p.product_id = oi.product_id

LEFT JOIN order_reviews r
ON oi.order_id = r.order_id

GROUP BY

    p.product_id,
    pct.product_category_name_english;

/*==========================================================
VIEW 5 : DELIVERY PERFORMANCE
==========================================================*/

CREATE VIEW public.vw_delivery_performance AS

SELECT

o.order_id,

o.customer_id,

o.order_status,

o.order_purchase_timestamp,

o.order_delivered_customer_date,

o.order_estimated_delivery_date,

EXTRACT(DAY FROM
(o.order_delivered_customer_date-o.order_purchase_timestamp))
AS delivery_days,

EXTRACT(DAY FROM
(o.order_delivered_customer_date-o.order_estimated_delivery_date))
AS delay_days,

CASE

WHEN o.order_delivered_customer_date>
o.order_estimated_delivery_date

THEN 'Late'

ELSE 'On Time'

END AS delivery_status

FROM orders o

WHERE o.order_status='delivered';

/*==========================================================
VIEW 6 : REVIEW SUMMARY
==========================================================*/

CREATE VIEW public.vw_review_summary AS

SELECT

r.review_score,

COUNT(*) AS total_reviews,

ROUND(AVG(oi.price),2) AS average_order_value,

ROUND(AVG(oi.freight_value),2) AS average_freight,

ROUND(
AVG(
EXTRACT(DAY FROM
(o.order_delivered_customer_date-o.order_purchase_timestamp))
),2) AS average_delivery_days

FROM order_reviews r

JOIN orders o

ON r.order_id=o.order_id

JOIN order_items oi

ON o.order_id=oi.order_id

GROUP BY

r.review_score

ORDER BY

r.review_score;
