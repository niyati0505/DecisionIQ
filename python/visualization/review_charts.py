import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.database import load_view
from utils.constants import REVIEW_VIEW
from utils.chart_utils import (
    create_bar,
    create_pie,
    save_chart
)

# =====================================================
# LOAD DATA
# =====================================================

reviews = load_view(REVIEW_VIEW)

print("Review Data Loaded Successfully!")
print(reviews.head())


# =====================================================
# CHART 1
# Review Score Distribution
# =====================================================

fig = create_bar(
    reviews,
    x="review_score",
    y="total_reviews",
    title="Review Score Distribution"
)

save_chart(fig, "review_distribution")


# =====================================================
# CHART 2
# Average Order Value by Rating
# =====================================================

fig = create_bar(
    reviews,
    x="review_score",
    y="average_order_value",
    title="Average Order Value by Review Score"
)

save_chart(fig, "average_order_value_rating")


# =====================================================
# CHART 3
# Average Freight by Rating
# =====================================================

fig = create_bar(
    reviews,
    x="review_score",
    y="average_freight",
    title="Average Freight Cost by Review Score"
)

save_chart(fig, "average_freight_rating")


# =====================================================
# CHART 4
# Average Delivery Days by Rating
# =====================================================

fig = create_bar(
    reviews,
    x="review_score",
    y="average_delivery_days",
    title="Average Delivery Days by Review Score"
)

save_chart(fig, "delivery_days_rating")


# =====================================================
# CHART 5
# Positive vs Negative Reviews
# =====================================================

positive = reviews[reviews["review_score"] >= 4]["total_reviews"].sum()
negative = reviews[reviews["review_score"] <= 2]["total_reviews"].sum()
neutral = reviews[reviews["review_score"] == 3]["total_reviews"].sum()

review_summary = {
    "Category": ["Positive", "Neutral", "Negative"],
    "Reviews": [positive, neutral, negative]
}

import pandas as pd

summary_df = pd.DataFrame(review_summary)

fig = create_pie(
    summary_df,
    names="Category",
    values="Reviews",
    title="Positive vs Neutral vs Negative Reviews"
)

save_chart(fig, "review_sentiment")


# =====================================================
# CHART 6
# Review Percentage
# =====================================================

reviews["Percentage"] = (
    reviews["total_reviews"] /
    reviews["total_reviews"].sum()
) * 100

fig = create_bar(
    reviews,
    x="review_score",
    y="Percentage",
    title="Review Percentage"
)

save_chart(fig, "review_percentage")


# =====================================================
# CHART 7
# Customer Satisfaction Score
# =====================================================

reviews["Weighted Score"] = (
    reviews["review_score"] *
    reviews["total_reviews"]
)

overall_score = (
    reviews["Weighted Score"].sum() /
    reviews["total_reviews"].sum()
)

print(f"\nOverall Customer Satisfaction Score : {overall_score:.2f}/5")

print("\nAll Review Charts Generated Successfully!")