DROP VIEW IF EXISTS vw_ml_sales_forecasting;

CREATE VIEW vw_ml_sales_forecasting AS

SELECT

    DATE_TRUNC('month', o.order_purchase_timestamp)::DATE AS sales_month,

    SUM(op.payment_value) AS total_sales,

    COUNT(DISTINCT o.order_id) AS total_orders,

    COUNT(DISTINCT o.customer_id) AS total_customers,

    COUNT(DISTINCT oi.product_id) AS total_products,

    AVG(op.payment_value) AS average_order_value,

    AVG(r.review_score) AS average_review_score,

    AVG(
        EXTRACT(
            DAY FROM (
                o.order_delivered_customer_date -
                o.order_purchase_timestamp
            )
        )
    ) AS average_delivery_days

FROM orders o

JOIN order_payments op
ON o.order_id = op.order_id

JOIN order_items oi
ON o.order_id = oi.order_id

LEFT JOIN order_reviews r
ON o.order_id = r.order_id

WHERE
    o.order_status = 'delivered'
    AND o.order_purchase_timestamp IS NOT NULL
    AND o.order_delivered_customer_date IS NOT NULL

GROUP BY
    DATE_TRUNC('month', o.order_purchase_timestamp)

ORDER BY
    sales_month;