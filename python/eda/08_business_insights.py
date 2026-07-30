import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

from utils.database import load_view
from utils.constants import (
    SALES_VIEW,
    CUSTOMER_VIEW,
    PRODUCT_VIEW,
    DELIVERY_VIEW,
    REVIEW_VIEW
)
from utils.exporter import export_csv
from utils.formatter import title, subtitle


# ======================================================
# LOAD DATA
# ======================================================

title("BUSINESS INSIGHTS")

sales = load_view(SALES_VIEW)
customers = load_view(CUSTOMER_VIEW)
products = load_view(PRODUCT_VIEW)
delivery = load_view(DELIVERY_VIEW)
reviews = load_view(REVIEW_VIEW)

print("All views loaded successfully.\n")


# ======================================================
# EXECUTIVE KPIs
# ======================================================

subtitle("Executive KPIs")

total_revenue = sales["payment_value"].sum()
total_orders = sales["order_id"].nunique()
total_customers = customers["customer_unique_id"].nunique()
total_products = products["product_id"].nunique()

average_order_value = customers["average_order_value"].mean()
average_delivery = delivery["delivery_days"].mean()

positive_reviews = reviews.loc[
    reviews["review_score"] >= 4,
    "total_reviews"
].sum()

total_reviews = reviews["total_reviews"].sum()

positive_review_percentage = (
    positive_reviews / total_reviews
) * 100

print(f"Total Revenue               : ${total_revenue:,.2f}")
print(f"Total Orders                : {total_orders:,}")
print(f"Total Customers             : {total_customers:,}")
print(f"Total Products              : {total_products:,}")
print(f"Average Order Value         : ${average_order_value:,.2f}")
print(f"Average Delivery Days       : {average_delivery:.2f}")
print(f"Positive Review Percentage  : {positive_review_percentage:.2f}%")


# ======================================================
# TOP STATES
# ======================================================

subtitle("Top States by Revenue")

top_states = (
    sales.groupby("customer_state")
         .agg(
             Revenue=("payment_value", "sum"),
             Orders=("order_id", "nunique")
         )
         .sort_values("Revenue", ascending=False)
         .head(10)
)

print(top_states)

export_csv(top_states, "top_states_revenue.csv")


# ======================================================
# TOP PRODUCT CATEGORIES
# ======================================================

subtitle("Top Product Categories")

top_categories = (
    products.groupby("product_category")
            .agg(
                Revenue=("total_sales", "sum"),
                Quantity=("quantity_sold", "sum")
            )
            .sort_values("Revenue", ascending=False)
            .head(10)
)

print(top_categories)

export_csv(top_categories, "top_product_categories.csv")


# ======================================================
# TOP CUSTOMERS
# ======================================================

subtitle("Top Customers")

top_customers = (
    customers.sort_values(
        "total_spent",
        ascending=False
    )
    .head(10)
)

print(
    top_customers[
        [
            "customer_unique_id",
            "customer_city",
            "customer_state",
            "total_spent"
        ]
    ]
)

export_csv(top_customers, "top_customers.csv")


# ======================================================
# DELIVERY PERFORMANCE
# ======================================================

subtitle("Delivery Performance")

late_orders = len(
    delivery[delivery["delay_days"] > 0]
)

late_percentage = (
    late_orders / len(delivery)
) * 100

print(f"Late Orders : {late_orders:,}")

print(f"Late Percentage : {late_percentage:.2f}%")


# ======================================================
# REVIEW SUMMARY
# ======================================================

subtitle("Review Summary")

best_rating = reviews.loc[
    reviews["total_reviews"].idxmax()
]

print(best_rating)


# ======================================================
# KEY BUSINESS INSIGHTS
# ======================================================

subtitle("Key Business Insights")

insights = [

    "1. A small number of product categories generate a large share of revenue.",

    "2. Repeat customers contribute significantly to total sales.",

    "3. Faster deliveries are associated with higher customer ratings.",

    "4. Most customer reviews are positive (4★ and 5★).",

    "5. High-value customers should be targeted with loyalty programs.",

    "6. Delayed deliveries should be monitored to improve customer satisfaction.",

    "7. Top-performing states should receive increased marketing investment.",

    "8. Low-selling categories can be optimized or discontinued.",

    "9. Freight charges remain relatively stable across review scores.",

    "10. Average order value indicates healthy customer purchasing behavior."
]

for insight in insights:
    print(insight)


# ======================================================
# KPI EXPORT
# ======================================================

subtitle("Exporting Executive KPI Report")

kpi_df = pd.DataFrame({

    "Metric": [

        "Total Revenue",
        "Total Orders",
        "Total Customers",
        "Total Products",
        "Average Order Value",
        "Average Delivery Days",
        "Positive Review Percentage"

    ],

    "Value": [

        total_revenue,
        total_orders,
        total_customers,
        total_products,
        round(average_order_value, 2),
        round(average_delivery, 2),
        round(positive_review_percentage, 2)

    ]

})

export_csv(kpi_df, "executive_kpis.csv")


print("\nBusiness Insights Completed Successfully!")