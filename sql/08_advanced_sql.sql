/*
==========================================================
Module: Advanced SQL Analytics
Project: DecisionIQ
Author: Niyati Seth

Objective:
Demonstrate advanced SQL techniques for business analysis,
including CTEs, window functions, ranking, running totals,
moving averages, and customer segmentation.

==========================================================
*/

/*==========================================================
1. Top 10 Highest Spending Customers
==========================================================*/

WITH customer_sales AS
(
    SELECT
        c.customer_unique_id,
        SUM(op.payment_value) AS total_spent

    FROM customers c

    JOIN orders o
        ON c.customer_id = o.customer_id

    JOIN order_payments op
        ON o.order_id = op.order_id

    GROUP BY c.customer_unique_id
)

SELECT *

FROM customer_sales

ORDER BY total_spent DESC

LIMIT 10;

/*==========================================================
2. Seller Ranking
==========================================================*/

SELECT

    seller_id,

    ROUND(SUM(price),2) AS revenue,

    RANK() OVER
    (
        ORDER BY SUM(price) DESC
    ) AS seller_rank

FROM order_items

GROUP BY seller_id;

/*==========================================================
3. Product Category Ranking
==========================================================*/

SELECT

    p.product_category_name,

    ROUND(SUM(oi.price),2) AS revenue,

    DENSE_RANK() OVER
    (
        ORDER BY SUM(oi.price) DESC
    ) AS category_rank

FROM products p

JOIN order_items oi

ON p.product_id=oi.product_id

GROUP BY p.product_category_name;

/*==========================================================
4. Running Total of Revenue
==========================================================*/

WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',o.order_purchase_timestamp) AS month,

SUM(op.payment_value) AS revenue

FROM orders o

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY month
)

SELECT

month,

revenue,

SUM(revenue)

OVER

(
ORDER BY month
)

AS running_total

FROM monthly_sales;

/*==========================================================
5. Moving Average
==========================================================*/

WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',order_purchase_timestamp) AS month,

SUM(payment_value) revenue

FROM orders o

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY month
)

SELECT

month,

revenue,

ROUND(

AVG(revenue)

OVER(

ORDER BY month

ROWS BETWEEN 2 PRECEDING

AND CURRENT ROW

),2)

AS moving_average

FROM monthly_sales;

/*==========================================================
6. Previous Month Revenue
==========================================================*/

WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',order_purchase_timestamp) AS month,

SUM(payment_value) revenue

FROM orders o

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY month
)

SELECT

month,

revenue,

LAG(revenue)

OVER

(
ORDER BY month
)

AS previous_month

FROM monthly_sales;

/*==========================================================
7. Next Month Revenue
==========================================================*/

WITH monthly_sales AS
(
SELECT

DATE_TRUNC('month',order_purchase_timestamp) AS month,

SUM(payment_value) revenue

FROM orders o

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY month
)

SELECT

month,

revenue,

LEAD(revenue)

OVER

(
ORDER BY month
)

AS next_month

FROM monthly_sales;

/*==========================================================
8. Top Customer per State
==========================================================*/

WITH customer_state_sales AS
(
SELECT

c.customer_state,

c.customer_unique_id,

SUM(op.payment_value) total_spent

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY

c.customer_state,

c.customer_unique_id
)

SELECT *

FROM

(

SELECT *,

ROW_NUMBER()

OVER

(

PARTITION BY customer_state

ORDER BY total_spent DESC

)

rn

FROM customer_state_sales

)x

WHERE rn=1;

/*==========================================================
9. Customer Segmentation
==========================================================*/

WITH customer_sales AS
(
SELECT

c.customer_unique_id,

SUM(op.payment_value) total_spent

FROM customers c

JOIN orders o

ON c.customer_id=o.customer_id

JOIN order_payments op

ON o.order_id=op.order_id

GROUP BY c.customer_unique_id
)

SELECT

customer_unique_id,

total_spent,

CASE

WHEN total_spent>=1000 THEN 'Premium'

WHEN total_spent>=500 THEN 'Gold'

WHEN total_spent>=200 THEN 'Silver'

ELSE 'Regular'

END

AS customer_segment

FROM customer_sales;

/*==========================================================
10. Top Products within Each Category
==========================================================*/

WITH product_sales AS
(
SELECT

p.product_category_name,

oi.product_id,

SUM(oi.price) revenue

FROM products p

JOIN order_items oi

ON p.product_id=oi.product_id

GROUP BY

p.product_category_name,

oi.product_id
)

SELECT *

FROM

(

SELECT *,

ROW_NUMBER()

OVER

(

PARTITION BY product_category_name

ORDER BY revenue DESC

)

rn

FROM product_sales

)x

WHERE rn<=5;

