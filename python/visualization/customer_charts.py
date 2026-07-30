import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.database import load_view
from utils.constants import CUSTOMER_VIEW
from utils.chart_utils import (
    create_bar,
    create_histogram,
    save_chart
)

# =====================================================
# LOAD DATA
# =====================================================

customers = load_view(CUSTOMER_VIEW)

print("Customer Data Loaded Successfully!")
print(customers.head())

# =====================================================
# CHART 1
# Customers by State
# =====================================================

state_customers = (
    customers.groupby("customer_state")["customer_id"]
             .count()
             .sort_values(ascending=False)
             .head(10)
             .reset_index(name="Customers")
)

fig = create_bar(
    state_customers,
    x="customer_state",
    y="Customers",
    title="Top 10 States by Customers"
)

save_chart(fig, "customers_by_state")

# =====================================================
# CHART 2
# Customers by City
# =====================================================

city_customers = (
    customers.groupby("customer_city")["customer_id"]
             .count()
             .sort_values(ascending=False)
             .head(10)
             .reset_index(name="Customers")
)

fig = create_bar(
    city_customers,
    x="customer_city",
    y="Customers",
    title="Top 10 Cities by Customers"
)

save_chart(fig, "customers_by_city")

# =====================================================
# CHART 3
# Top Spending Customers
# =====================================================

top_customers = (
    customers.sort_values("total_spent", ascending=False)
             .head(10)
)

fig = create_bar(
    top_customers,
    x="customer_id",
    y="total_spent",
    title="Top 10 Customers by Spending"
)

save_chart(fig, "top_spending_customers")

# =====================================================
# CHART 4
# Revenue by State
# =====================================================

state_revenue = (
    customers.groupby("customer_state")["total_spent"]
             .sum()
             .sort_values(ascending=False)
             .head(10)
             .reset_index()
)

fig = create_bar(
    state_revenue,
    x="customer_state",
    y="total_spent",
    title="Revenue by State"
)

save_chart(fig, "revenue_by_customer_state")

# =====================================================
# CHART 5
# Average Order Value by State
# =====================================================

avg_order = (
    customers.groupby("customer_state")["average_order_value"]
             .mean()
             .sort_values(ascending=False)
             .head(10)
             .reset_index()
)

fig = create_bar(
    avg_order,
    x="customer_state",
    y="average_order_value",
    title="Average Order Value by State"
)

save_chart(fig, "average_order_value_state")

# =====================================================
# CHART 6
# Orders by State
# =====================================================

orders = (
    customers.groupby("customer_state")["total_orders"]
             .sum()
             .sort_values(ascending=False)
             .head(10)
             .reset_index()
)

fig = create_bar(
    orders,
    x="customer_state",
    y="total_orders",
    title="Orders by State"
)

save_chart(fig, "orders_by_state_customer")

# =====================================================
# CHART 7
# Customer Spending Distribution
# =====================================================

fig = create_histogram(
    customers,
    column="total_spent",
    title="Customer Spending Distribution"
)

save_chart(fig, "customer_spending_distribution")

print("\nAll Customer Charts Generated Successfully!")