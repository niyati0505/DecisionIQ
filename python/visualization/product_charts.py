import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.database import load_view
from utils.constants import PRODUCT_VIEW
from utils.chart_utils import (
    create_bar,
    create_histogram,
    create_scatter,
    save_chart
)

# =====================================================
# LOAD DATA
# =====================================================

products = load_view(PRODUCT_VIEW)

print("Product Data Loaded Successfully!")
print(products.head())

# =====================================================
# CHART 1
# Top Selling Categories
# =====================================================

category_sales = (
    products.groupby("product_category")["total_sales"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
)

fig = create_bar(
    category_sales,
    x="product_category",
    y="total_sales",
    title="Top 10 Categories by Sales"
)

save_chart(fig, "top_categories_sales")

# =====================================================
# CHART 2
# Top Categories by Quantity Sold
# =====================================================

category_quantity = (
    products.groupby("product_category")["quantity_sold"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
)

fig = create_bar(
    category_quantity,
    x="product_category",
    y="quantity_sold",
    title="Top 10 Categories by Quantity Sold"
)

save_chart(fig, "top_categories_quantity")

# =====================================================
# CHART 3
# Top Products by Revenue
# =====================================================

top_products = (
    products.sort_values("total_sales", ascending=False)
            .head(10)
)

fig = create_bar(
    top_products,
    x="product_id",
    y="total_sales",
    title="Top 10 Products by Revenue"
)

save_chart(fig, "top_products_revenue")

# =====================================================
# CHART 4
# Average Price by Category
# =====================================================

avg_price = (
    products.groupby("product_category")["average_price"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
)

fig = create_bar(
    avg_price,
    x="product_category",
    y="average_price",
    title="Average Product Price by Category"
)

save_chart(fig, "average_price_category")

# =====================================================
# CHART 5
# Average Freight by Category
# =====================================================

avg_freight = (
    products.groupby("product_category")["average_freight"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
)

fig = create_bar(
    avg_freight,
    x="product_category",
    y="average_freight",
    title="Average Freight Cost by Category"
)

save_chart(fig, "average_freight_category")

# =====================================================
# CHART 6
# Average Review Score by Category
# =====================================================

reviews = (
    products.groupby("product_category")["average_review_score"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
)

fig = create_bar(
    reviews,
    x="product_category",
    y="average_review_score",
    title="Average Review Score by Category"
)

save_chart(fig, "review_score_category")

# =====================================================
# CHART 7
# Product Price Distribution
# =====================================================

fig = create_histogram(
    products,
    column="average_price",
    title="Average Product Price Distribution"
)

save_chart(fig, "price_distribution")

# =====================================================
# CHART 8
# Price vs Review Score
# =====================================================

fig = create_scatter(
    products,
    x="average_price",
    y="average_review_score",
    title="Price vs Review Score"
)

save_chart(fig, "price_vs_review")

print("\nAll Product Charts Generated Successfully!")