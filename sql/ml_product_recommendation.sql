DROP VIEW IF EXISTS vw_ml_product_recommendation;

CREATE VIEW vw_ml_product_recommendation AS

SELECT

    c.customer_unique_id,

    oi.product_id,

    COUNT(*) AS purchase_count,

    SUM(op.payment_value) AS total_spent,

    AVG(r.review_score) AS average_review_score,

    COUNT(DISTINCT o.order_id) AS total_orders

FROM customers c

JOIN orders o
ON c.customer_id = o.customer_id

JOIN order_items oi
ON o.order_id = oi.order_id

JOIN order_payments op
ON o.order_id = op.order_id

LEFT JOIN order_reviews r
ON o.order_id = r.order_id

WHERE
    o.order_status = 'delivered'

GROUP BY

    c.customer_unique_id,
    oi.product_id

ORDER BY

    c.customer_unique_id,
    purchase_count DESC;