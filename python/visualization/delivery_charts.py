import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

from utils.database import load_view
from utils.constants import DELIVERY_VIEW
from utils.chart_utils import (
    create_bar,
    create_histogram,
    create_line,
    create_pie,
    save_chart
)

# =====================================================
# LOAD DATA
# =====================================================

delivery = load_view(DELIVERY_VIEW)

print("Delivery Data Loaded Successfully!")
print(delivery.head())

delivery["order_purchase_timestamp"] = pd.to_datetime(
    delivery["order_purchase_timestamp"]
)

delivery["Month"] = (
    delivery["order_purchase_timestamp"]
        .dt.to_period("M")
        .astype(str)
)

# =====================================================
# CHART 1
# Delivery Time Distribution
# =====================================================

fig = create_histogram(
    delivery,
    column="delivery_days",
    title="Delivery Time Distribution"
)

save_chart(fig, "delivery_days_distribution")


# =====================================================
# CHART 2
# Delay Distribution
# =====================================================

fig = create_histogram(
    delivery,
    column="delay_days",
    title="Delay Days Distribution"
)

save_chart(fig, "delay_days_distribution")


# =====================================================
# CHART 3
# Delivery Status
# =====================================================

status = (
    delivery.groupby("delivery_status")
            .size()
            .reset_index(name="Orders")
)

fig = create_pie(
    status,
    names="delivery_status",
    values="Orders",
    title="Delivery Status"
)

save_chart(fig, "delivery_status")


# =====================================================
# CHART 4
# Order Status
# =====================================================

orders = (
    delivery.groupby("order_status")
            .size()
            .reset_index(name="Orders")
)

fig = create_bar(
    orders,
    x="order_status",
    y="Orders",
    title="Order Status Distribution"
)

save_chart(fig, "order_status")


# =====================================================
# CHART 5
# Monthly Average Delivery Time
# =====================================================

monthly_delivery = (
    delivery.groupby("Month")["delivery_days"]
            .mean()
            .reset_index()
)

fig = create_line(
    monthly_delivery,
    x="Month",
    y="delivery_days",
    title="Average Delivery Time by Month"
)

save_chart(fig, "monthly_delivery_time")


# =====================================================
# CHART 6
# Monthly Average Delay
# =====================================================

monthly_delay = (
    delivery.groupby("Month")["delay_days"]
            .mean()
            .reset_index()
)

fig = create_line(
    monthly_delay,
    x="Month",
    y="delay_days",
    title="Average Delay by Month"
)

save_chart(fig, "monthly_delay")


print("\nAll Delivery Charts Generated Successfully!")