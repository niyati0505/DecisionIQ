/*
==========================================================
Module: Review Analysis
Project: DecisionIQ
Author: Niyati Seth

Objective:
Analyze customer satisfaction using review scores and
identify factors influencing customer experience.

==========================================================
*/

/*==========================================================
1. Average Review Score
==========================================================*/

SELECT
    ROUND(AVG(review_score), 2) AS average_review_score
FROM order_reviews;

/*==========================================================
2. Review Score Distribution
==========================================================*/

SELECT
    review_score,
    COUNT(*) AS total_reviews
FROM order_reviews
GROUP BY review_score
ORDER BY review_score DESC;

/*==========================================================
3. Monthly Review Trend
==========================================================*/

SELECT
    DATE_TRUNC('month', review_creation_date) AS review_month,
    ROUND(AVG(review_score), 2) AS average_rating,
    COUNT(*) AS total_reviews
FROM order_reviews
GROUP BY review_month
ORDER BY review_month;

/*==========================================================
4. Best Rated Categories
==========================================================*/

SELECT
    p.product_category_name,
    ROUND(AVG(r.review_score),2) AS average_rating,
    COUNT(*) AS total_reviews
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
HAVING COUNT(*) >= 30
ORDER BY average_rating DESC
LIMIT 10;

/*==========================================================
5. Lowest Rated Categories
==========================================================*/

SELECT
    p.product_category_name,
    ROUND(AVG(r.review_score),2) AS average_rating,
    COUNT(*) AS total_reviews
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
JOIN order_items oi
    ON o.order_id = oi.order_id
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
HAVING COUNT(*) >= 30
ORDER BY average_rating ASC
LIMIT 10;


/*==========================================================
6. Seller Ratings
==========================================================*/

SELECT
    oi.seller_id,
    ROUND(AVG(r.review_score),2) AS average_rating,
    COUNT(*) AS total_reviews
FROM order_reviews r
JOIN order_items oi
    ON r.order_id = oi.order_id
GROUP BY oi.seller_id
HAVING COUNT(*) >= 20
ORDER BY average_rating DESC;


/*==========================================================
7. Delivery Time vs Review Score
==========================================================*/

SELECT
    r.review_score,
    ROUND(
        AVG(
            EXTRACT(
                DAY FROM (
                    o.order_delivered_customer_date -
                    o.order_purchase_timestamp
                )
            )
        ),
        2
    ) AS average_delivery_days
FROM order_reviews r
JOIN orders o
    ON r.order_id = o.order_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score DESC;

/*==========================================================
8. Late Deliveries and Reviews
==========================================================*/

SELECT
    CASE
        WHEN order_delivered_customer_date <= order_estimated_delivery_date
            THEN 'On Time'
        ELSE 'Late'
    END AS delivery_status,

    ROUND(AVG(r.review_score),2) AS average_review,

    COUNT(*) AS total_orders

FROM orders o

JOIN order_reviews r
    ON o.order_id = r.order_id

WHERE order_delivered_customer_date IS NOT NULL

GROUP BY delivery_status;

/*==========================================================
9. Most Reviewed Products
==========================================================*/

SELECT
    oi.product_id,
    COUNT(*) AS review_count,
    ROUND(AVG(r.review_score),2) AS average_rating
FROM order_reviews r
JOIN order_items oi
    ON r.order_id = oi.order_id
GROUP BY oi.product_id
ORDER BY review_count DESC
LIMIT 10;

/*==========================================================
10. Customer Satisfaction Classification
==========================================================*/

SELECT
    CASE
        WHEN review_score = 5 THEN 'Excellent'
        WHEN review_score = 4 THEN 'Good'
        WHEN review_score = 3 THEN 'Average'
        ELSE 'Poor'
    END AS satisfaction_level,

    COUNT(*) AS total_reviews

FROM order_reviews

GROUP BY satisfaction_level

ORDER BY total_reviews DESC;

