# Database Design

## 1. Introduction

The DecisionIQ project uses PostgreSQL as its relational database management system.

The database stores transactional e-commerce data obtained from the Olist Brazilian E-commerce dataset.

The database has been designed to efficiently support analytical queries, business reporting, dashboard creation, and predictive analytics.

---

# 2. Database Overview

The database consists of nine tables representing different business entities involved in an e-commerce platform.

These entities include:

- Customers
- Orders
- Order Items
- Products
- Sellers
- Payments
- Reviews
- Geolocation
- Product Category Translation

Each table stores a specific business entity while relationships between tables maintain data integrity.

---

# 3. Database Schema

Insert the ER Diagram below.

![ER Diagram](../images/ER_Diagram.png)

---

# 4. Table Description

## 4.1 Customers

Purpose:
Stores customer information.

Primary Key:
- customer_id

Important Columns:
- customer_unique_id
- customer_city
- customer_state

Relationship:
One customer can place multiple orders.

---

## 4.2 Orders

Purpose:
Stores order details.

Primary Key:
- order_id

Foreign Key:
- customer_id → customers

Important Columns:
- order_status
- order_purchase_timestamp
- order_delivered_customer_date

Relationship:
Each order belongs to one customer.

---

## 4.3 Order Items

Purpose:
Stores products purchased in each order.

Composite Primary Key:
- order_id
- order_item_id

Foreign Keys:
- order_id
- product_id
- seller_id

Relationship:
Connects orders, products, and sellers.

---

## 4.4 Products

Purpose:
Stores product information.

Primary Key:
- product_id

Important Columns:
- product_category_name
- product_weight_g
- product_length_cm

Relationship:
One product can appear in multiple orders.

---

## 4.5 Sellers

Purpose:
Stores seller information.

Primary Key:
- seller_id

Relationship:
One seller can sell multiple products.

---

## 4.6 Order Payments

Purpose:
Stores payment information.

Composite Primary Key:
- order_id
- payment_sequential

Important Columns:
- payment_type
- payment_installments
- payment_value

Relationship:
Each order can have multiple payment records.

---

## 4.7 Order Reviews

Purpose:
Stores customer feedback.

Foreign Key:
- order_id

Important Columns:
- review_score
- review_comment_message

Relationship:
Each review belongs to an order.

---

## 4.8 Geolocation

Purpose:
Stores geographical information.

Important Columns:
- zip code
- latitude
- longitude
- city
- state

Relationship:
Used for geographical analysis.

---

## 4.9 Product Category Translation

Purpose:
Translates Portuguese product category names into English.

Primary Key:
- product_category_name

Relationship:
Linked with the Products table.

---

# 5. Relationship Summary

The following relationships exist:

Customers (1) ------ (M) Orders

Orders (1) --------- (M) Order Items

Orders (1) --------- (M) Order Payments

Orders (1) --------- (M) Order Reviews

Products (1) ------- (M) Order Items

Sellers (1) -------- (M) Order Items

Products (M) ------- (1) Product Category Translation

---

# 6. Data Integrity

The database uses:

- Primary Keys
- Foreign Keys
- Composite Keys
- Relational Design

These constraints ensure data consistency and maintain relationships between business entities.

---

# 7. Why PostgreSQL?

PostgreSQL was selected because it provides:

- ACID compliance
- High-performance SQL execution
- Advanced analytical functions
- Window functions
- CTE support
- Excellent integration with Python and Power BI

---

# 8. Conclusion

The relational database design provides a strong foundation for business analytics.

The schema enables efficient querying of customer behavior, product sales, seller performance, payment trends, delivery analysis, and customer satisfaction.

This database will be used throughout the DecisionIQ project for SQL analysis, Python analytics, Power BI dashboards, and predictive modeling.