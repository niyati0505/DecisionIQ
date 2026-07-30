import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.database import load_view
from utils.constants import CUSTOMER_VIEW
from utils.formatter import title, subtitle
from utils.exporter import export_csv
from utils.statistics import summary_statistics

import pandas as pd


# ---------------------------------
# Load Data
# ---------------------------------

title("CUSTOMER ANALYSIS")

df = load_view(CUSTOMER_VIEW)

print("\nDataset Shape:", df.shape)


# ---------------------------------
# Dataset Preview
# ---------------------------------

subtitle("First 5 Records")

print(df.head())


# ---------------------------------
# Summary Statistics
# ---------------------------------

subtitle("Summary Statistics")

print(summary_statistics(df))


# ---------------------------------
# Top Customers by Spending
# ---------------------------------

subtitle("Top 10 Customers by Total Spending")

top_spenders = (
    df.sort_values("total_spent", ascending=False)
      .head(10)
)

print(
    top_spenders[
        [
            "customer_unique_id",
            "customer_city",
            "customer_state",
            "total_orders",
            "total_spent",
        ]
    ]
)

export_csv(top_spenders, "top_10_customers.csv")


# ---------------------------------
# Top Customers by Orders
# ---------------------------------

subtitle("Top 10 Customers by Number of Orders")

top_orders = (
    df.sort_values("total_orders", ascending=False)
      .head(10)
)

print(
    top_orders[
        [
            "customer_unique_id",
            "customer_city",
            "customer_state",
            "total_orders",
            "total_spent",
        ]
    ]
)

export_csv(top_orders, "top_customers_by_orders.csv")


# ---------------------------------
# Customers by State
# ---------------------------------

subtitle("Customers by State")

state_summary = (
    df.groupby("customer_state")
      .agg(
          customers=("customer_unique_id", "nunique"),
          total_revenue=("total_spent", "sum"),
          average_spending=("total_spent", "mean"),
      )
      .sort_values("customers", ascending=False)
)

print(state_summary)

export_csv(state_summary, "customer_state_summary.csv")


# ---------------------------------
# Customers by City
# ---------------------------------

subtitle("Top 15 Cities")

city_summary = (
    df.groupby("customer_city")
      .agg(
          customers=("customer_unique_id", "nunique"),
          total_revenue=("total_spent", "sum"),
      )
      .sort_values("customers", ascending=False)
      .head(15)
)

print(city_summary)

export_csv(city_summary, "customer_city_summary.csv")


# ---------------------------------
# Repeat Customers
# ---------------------------------

subtitle("Repeat Customers")

repeat_customers = df[df["total_orders"] > 1]

print("Repeat Customers :", len(repeat_customers))

print(
    "Repeat Customer Percentage : {:.2f}%".format(
        len(repeat_customers) / len(df) * 100
    )
)


# ---------------------------------
# Spending Distribution
# ---------------------------------

subtitle("Spending Distribution")

print(df["total_spent"].describe())


# ---------------------------------
# Average Order Value
# ---------------------------------

subtitle("Average Order Value")

print(
    "Average Order Value : {:.2f}".format(
        df["average_order_value"].mean()
    )
)


# ---------------------------------
# Business Insights
# ---------------------------------

subtitle("Business Insights")

print(f"Total Customers           : {df['customer_unique_id'].nunique()}")
print(f"Total Revenue             : {df['total_spent'].sum():.2f}")
print(f"Average Customer Spend    : {df['total_spent'].mean():.2f}")
print(f"Average Orders/Customer   : {df['total_orders'].mean():.2f}")
print(f"Highest Customer Spend    : {df['total_spent'].max():.2f}")
print(f"Highest Order Count       : {df['total_orders'].max()}")

print("\nCustomer Analysis Completed Successfully!")