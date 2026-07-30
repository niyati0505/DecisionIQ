DROP VIEW IF EXISTS vw_ml_customer_churn_prediction;

CREATE VIEW vw_ml_customer_churn_prediction AS

WITH max_date AS (

    SELECT
        MAX(order_purchase_timestamp) AS latest_date
    FROM orders

),

customer_orders AS (

    SELECT

        c.customer_unique_id,

        COUNT(DISTINCT o.order_id) AS total_orders,

        SUM(op.payment_value) AS total_spent,

        AVG(op.payment_value) AS average_order_value,

        AVG(r.review_score) AS average_review_score,

        MIN(o.order_purchase_timestamp) AS first_purchase,

        MAX(o.order_purchase_timestamp) AS last_purchase

    FROM customers c

    JOIN orders o
        ON c.customer_id = o.customer_id

    JOIN order_payments op
        ON o.order_id = op.order_id

    LEFT JOIN order_reviews r
        ON o.order_id = r.order_id

    WHERE o.order_status = 'delivered'

    GROUP BY c.customer_unique_id
)

SELECT

    co.customer_unique_id,

    co.total_orders,

    co.total_spent,

    co.average_order_value,

    co.average_review_score,

    EXTRACT(
        DAY FROM (
            co.last_purchase -
            co.first_purchase
        )
    ) AS customer_lifetime_days,

    EXTRACT(
        DAY FROM (
            md.latest_date -
            co.last_purchase
        )
    ) AS recency_days,

    CASE

        WHEN
            md.latest_date - co.last_purchase >
            INTERVAL '180 days'

        THEN 1

        ELSE 0

    END AS churned

FROM customer_orders co

CROSS JOIN max_date md

ORDER BY
    co.customer_unique_id;