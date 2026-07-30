import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

from utils.database import load_view
from utils.constants import DELIVERY_VIEW
from utils.exporter import export_csv
from utils.formatter import title, subtitle
from utils.statistics import summary_statistics


# ======================================================
# LOAD DATA
# ======================================================

title("DELIVERY ANALYSIS")

df = load_view(DELIVERY_VIEW)

print("\nDataset Shape :", df.shape)


# ======================================================
# DATE CONVERSION
# ======================================================

date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col])


# ======================================================
# PREVIEW
# ======================================================

subtitle("First 5 Records")

print(df.head())


# ======================================================
# SUMMARY
# ======================================================

subtitle("Summary Statistics")

print(summary_statistics(df))


# ======================================================
# DELIVERY KPIs
# ======================================================

subtitle("Delivery KPIs")

print(f"Average Delivery Days : {df['delivery_days'].mean():.2f}")
print(f"Median Delivery Days  : {df['delivery_days'].median():.2f}")
print(f"Minimum Delivery Days : {df['delivery_days'].min():.2f}")
print(f"Maximum Delivery Days : {df['delivery_days'].max():.2f}")

print(f"\nAverage Delay Days    : {df['delay_days'].mean():.2f}")
print(f"Maximum Delay Days    : {df['delay_days'].max():.2f}")


# ======================================================
# DELIVERY STATUS
# ======================================================

subtitle("Delivery Status Summary")

status_summary = (
    df.groupby("delivery_status")
      .size()
      .reset_index(name="Orders")
      .sort_values("Orders", ascending=False)
)

print(status_summary)

export_csv(status_summary, "delivery_status_summary.csv")


# ======================================================
# ORDER STATUS
# ======================================================

subtitle("Order Status Summary")

order_status = (
    df.groupby("order_status")
      .size()
      .reset_index(name="Orders")
      .sort_values("Orders", ascending=False)
)

print(order_status)

export_csv(order_status, "order_status_summary.csv")


# ======================================================
# FASTEST DELIVERIES
# ======================================================

subtitle("Top 10 Fastest Deliveries")

fastest = df.nsmallest(10, "delivery_days")

print(fastest)

export_csv(fastest, "fastest_deliveries.csv")


# ======================================================
# SLOWEST DELIVERIES
# ======================================================

subtitle("Top 10 Slowest Deliveries")

slowest = df.nlargest(10, "delivery_days")

print(slowest)

export_csv(slowest, "slowest_deliveries.csv")


# ======================================================
# MOST DELAYED ORDERS
# ======================================================

subtitle("Top 10 Most Delayed Orders")

most_delayed = df.nlargest(10, "delay_days")

print(most_delayed)

export_csv(most_delayed, "most_delayed_orders.csv")


# ======================================================
# LATE DELIVERIES
# ======================================================

subtitle("Late Deliveries")

late_orders = df[df["delay_days"] > 0]

print("Late Orders :", len(late_orders))

print(
    "Late Delivery Percentage : {:.2f}%".format(
        len(late_orders) / len(df) * 100
    )
)


# ======================================================
# ON-TIME DELIVERIES
# ======================================================

subtitle("On-Time Deliveries")

on_time = df[df["delay_days"] <= 0]

print("On-Time Orders :", len(on_time))

print(
    "On-Time Delivery Percentage : {:.2f}%".format(
        len(on_time) / len(df) * 100
    )
)


# ======================================================
# DELIVERY DAYS DISTRIBUTION
# ======================================================

subtitle("Delivery Days Distribution")

print(df["delivery_days"].describe())


# ======================================================
# DELAY DAYS DISTRIBUTION
# ======================================================

subtitle("Delay Days Distribution")

print(df["delay_days"].describe())


# ======================================================
# MONTHLY DELIVERY TREND
# ======================================================

subtitle("Monthly Orders")

df["purchase_month"] = (
    df["order_purchase_timestamp"]
      .dt.to_period("M")
      .astype(str)
)

monthly = (
    df.groupby("purchase_month")
      .size()
      .reset_index(name="Orders")
)

print(monthly)

export_csv(monthly, "monthly_orders.csv")


# ======================================================
# BUSINESS INSIGHTS
# ======================================================

subtitle("Business Insights")

print(f"Total Orders                 : {len(df):,}")

print(f"Average Delivery Days        : {df['delivery_days'].mean():.2f}")

print(f"Average Delay Days           : {df['delay_days'].mean():.2f}")

print(f"On-Time Deliveries           : {len(on_time):,}")

print(f"Late Deliveries              : {len(late_orders):,}")

print(
    f"On-Time Percentage           : {(len(on_time)/len(df))*100:.2f}%"
)

print(
    f"Late Delivery Percentage     : {(len(late_orders)/len(df))*100:.2f}%"
)

print("\nDelivery Analysis Completed Successfully!")