DROP VIEW IF EXISTS vw_ml_customer_segmentation;

CREATE VIEW vw_ml_customer_segmentation AS

SELECT

    c.customer_id,

    COUNT(DISTINCT o.order_id) AS total_orders,

    SUM(p.payment_value) AS total_spent,

    AVG(p.payment_value) AS average_order_value,

    MAX(p.payment_value) AS max_order_value,

    MIN(p.payment_value) AS min_order_value,

    AVG(r.review_score) AS average_review_score,

    AVG(
        EXTRACT(
            DAY FROM (
                o.order_delivered_customer_date -
                o.order_purchase_timestamp
            )
        )
    ) AS average_delivery_days,

    AVG(oi.freight_value) AS average_freight,

    MAX(o.order_purchase_timestamp) AS last_purchase_date

FROM customers c

JOIN orders o
ON c.customer_id = o.customer_id

JOIN order_payments p
ON o.order_id = p.order_id

JOIN order_items oi
ON o.order_id = oi.order_id

LEFT JOIN order_reviews r
ON o.order_id = r.order_id

WHERE o.order_status = 'delivered'

GROUP BY c.customer_id;