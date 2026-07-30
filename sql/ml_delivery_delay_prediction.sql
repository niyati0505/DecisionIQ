DROP VIEW IF EXISTS vw_ml_delivery_delay_prediction;

CREATE VIEW vw_ml_delivery_delay_prediction AS

SELECT

    o.order_id,

    o.customer_id,

    DATE_PART(
        'year',
        o.order_purchase_timestamp
    ) AS purchase_year,

    DATE_PART(
        'month',
        o.order_purchase_timestamp
    ) AS purchase_month,

    DATE_PART(
        'dow',
        o.order_purchase_timestamp
    ) AS purchase_day,

    EXTRACT(
        DAY FROM (
            o.order_delivered_customer_date -
            o.order_purchase_timestamp
        )
    ) AS delivery_days,

    EXTRACT(
        DAY FROM (
            o.order_estimated_delivery_date -
            o.order_purchase_timestamp
        )
    ) AS estimated_delivery_days,

    COUNT(DISTINCT oi.product_id) AS total_products,

    SUM(op.payment_value) AS order_value,

    AVG(r.review_score) AS review_score,

    CASE

        WHEN
            o.order_delivered_customer_date >
            o.order_estimated_delivery_date

        THEN 1

        ELSE 0

    END AS delayed

FROM orders o

JOIN order_items oi

ON o.order_id = oi.order_id

JOIN order_payments op

ON o.order_id = op.order_id

LEFT JOIN order_reviews r

ON o.order_id = r.order_id

WHERE

    o.order_status = 'delivered'

    AND o.order_purchase_timestamp IS NOT NULL

    AND o.order_delivered_customer_date IS NOT NULL

    AND o.order_estimated_delivery_date IS NOT NULL

GROUP BY

    o.order_id,

    o.customer_id,

    o.order_purchase_timestamp,

    o.order_delivered_customer_date,

    o.order_estimated_delivery_date

ORDER BY

    o.order_purchase_timestamp;