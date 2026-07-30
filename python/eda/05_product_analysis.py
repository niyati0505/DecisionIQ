import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.database import load_view
from utils.constants import PRODUCT_VIEW
from utils.formatter import title, subtitle
from utils.exporter import export_csv
from utils.statistics import summary_statistics

import pandas as pd


# ---------------------------------
# Load Data
# ---------------------------------

title("PRODUCT ANALYSIS")

df = load_view(PRODUCT_VIEW)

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
# Top Selling Products
# ---------------------------------

subtitle("Top 10 Products by Quantity Sold")

top_quantity = (
    df.sort_values("quantity_sold", ascending=False)
      .head(10)
)

print(top_quantity)

export_csv(top_quantity, "top_products_quantity.csv")


# ---------------------------------
# Highest Revenue Products
# ---------------------------------

subtitle("Top 10 Products by Revenue")

top_revenue = (
    df.sort_values("total_sales", ascending=False)
      .head(10)
)

print(top_revenue)

export_csv(top_revenue, "top_products_revenue.csv")


# ---------------------------------
# Category Performance
# ---------------------------------

subtitle("Product Category Performance")

category_summary = (
    df.groupby("product_category")
      .agg(
          total_products=("product_id", "count"),
          quantity_sold=("quantity_sold", "sum"),
          total_sales=("total_sales", "sum"),
          average_price=("average_price", "mean"),
          average_review=("average_review_score", "mean")
      )
      .sort_values("total_sales", ascending=False)
)

print(category_summary)

export_csv(category_summary, "product_category_summary.csv")


# ---------------------------------
# Average Product Price
# ---------------------------------

subtitle("Average Product Price")

print(
    "Average Price : ${:,.2f}".format(
        df["average_price"].mean()
    )
)


# ---------------------------------
# Most Expensive Products
# ---------------------------------

subtitle("Top 10 Highest Average Price Products")

highest_price = (
    df.sort_values("average_price", ascending=False)
      .head(10)
)

print(highest_price)

export_csv(highest_price, "highest_price_products.csv")


# ---------------------------------
# Freight Analysis
# ---------------------------------

subtitle("Average Freight Cost")

print(
    "Average Freight : ${:,.2f}".format(
        df["average_freight"].mean()
    )
)


# ---------------------------------
# Best Rated Products
# ---------------------------------

subtitle("Top Rated Products")

best_rated = (
    df.sort_values("average_review_score", ascending=False)
      .head(10)
)

print(best_rated)

export_csv(best_rated, "best_rated_products.csv")


# ---------------------------------
# Lowest Rated Products
# ---------------------------------

subtitle("Lowest Rated Products")

lowest_rated = (
    df.sort_values("average_review_score")
      .head(10)
)

print(lowest_rated)

export_csv(lowest_rated, "lowest_rated_products.csv")


# ---------------------------------
# Missing Categories
# ---------------------------------

subtitle("Products Without Category")

missing_categories = df["product_category"].isnull().sum()

print("Products without category:", missing_categories)


# ---------------------------------
# Business Insights
# ---------------------------------

subtitle("Business Insights")

print(f"Total Products              : {df['product_id'].nunique()}")
print(f"Total Quantity Sold         : {df['quantity_sold'].sum():,.0f}")
print(f"Total Revenue               : ${df['total_sales'].sum():,.2f}")
print(f"Average Product Price       : ${df['average_price'].mean():,.2f}")
print(f"Average Freight Cost        : ${df['average_freight'].mean():,.2f}")
print(f"Average Review Score        : {df['average_review_score'].mean():.2f}")

print("\nTop Revenue Category:")
print(category_summary.head(1))

print("\nProduct Analysis Completed Successfully!")