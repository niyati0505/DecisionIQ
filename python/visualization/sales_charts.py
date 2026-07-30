import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

from utils.database import load_view
from utils.constants import SALES_VIEW
from utils.chart_utils import (
    create_bar,
    create_line,
    create_pie,
    create_histogram,
    save_chart
)

# =====================================================
# LOAD DATA
# =====================================================

sales = load_view(SALES_VIEW)

print("Sales Data Loaded Successfully!")
print(sales.head())


# =====================================================
# DATE CONVERSION
# =====================================================

sales["order_purchase_timestamp"] = pd.to_datetime(
    sales["order_purchase_timestamp"]
)

sales["Month"] = (
    sales["order_purchase_timestamp"]
        .dt.to_period("M")
        .astype(str)
)


# =====================================================
# CHART 1
# Revenue by Month
# =====================================================

monthly_revenue = (
    sales.groupby("Month")["payment_value"]
         .sum()
         .reset_index()
)

fig = create_line(
    monthly_revenue,
    x="Month",
    y="payment_value",
    title="Monthly Revenue"
)

save_chart(fig, "monthly_revenue")


# =====================================================
# CHART 2
# Orders by Month
# =====================================================

monthly_orders = (
    sales.groupby("Month")["order_id"]
         .nunique()
         .reset_index(name="Orders")
)

fig = create_line(
    monthly_orders,
    x="Month",
    y="Orders",
    title="Monthly Orders"
)

save_chart(fig, "monthly_orders")


# =====================================================
# CHART 3
# Revenue by State
# =====================================================

state_revenue = (
    sales.groupby("customer_state")["payment_value"]
         .sum()
         .sort_values(ascending=False)
         .head(10)
         .reset_index()
)

fig = create_bar(
    state_revenue,
    x="customer_state",
    y="payment_value",
    title="Top 10 States by Revenue"
)

save_chart(fig, "revenue_by_state")


# =====================================================
# CHART 4
# Orders by State
# =====================================================

state_orders = (
    sales.groupby("customer_state")["order_id"]
         .nunique()
         .sort_values(ascending=False)
         .head(10)
         .reset_index(name="Orders")
)

fig = create_bar(
    state_orders,
    x="customer_state",
    y="Orders",
    title="Top 10 States by Orders"
)

save_chart(fig, "orders_by_state")


# =====================================================
# CHART 5
# Payment Type
# =====================================================

payment = (
    sales.groupby("payment_type")["payment_value"]
         .sum()
         .reset_index()
)

fig = create_pie(
    payment,
    names="payment_type",
    values="payment_value",
    title="Payment Method Distribution"
)

save_chart(fig, "payment_distribution")


# =====================================================
# CHART 6
# Revenue Distribution
# =====================================================

fig = create_histogram(
    sales,
    column="payment_value",
    title="Revenue Distribution"
)

save_chart(fig, "revenue_distribution")


# =====================================================
# CHART 7
# Revenue by Order Status
# =====================================================

status = (
    sales.groupby("order_status")["payment_value"]
         .sum()
         .reset_index()
)

fig = create_bar(
    status,
    x="order_status",
    y="payment_value",
    title="Revenue by Order Status"
)

save_chart(fig, "revenue_by_order_status")


print("\nAll Sales Charts Generated Successfully!")