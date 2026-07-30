import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd

from utils.database import load_view
from utils.constants import REVIEW_VIEW
from utils.exporter import export_csv
from utils.formatter import title, subtitle
from utils.statistics import summary_statistics


# ======================================================
# LOAD DATA
# ======================================================

title("REVIEW ANALYSIS")

df = load_view(REVIEW_VIEW)

print("\nDataset Shape :", df.shape)


# ======================================================
# PREVIEW
# ======================================================

subtitle("First 5 Records")

print(df)


# ======================================================
# SUMMARY
# ======================================================

subtitle("Summary Statistics")

print(summary_statistics(df))


# ======================================================
# REVIEW DISTRIBUTION
# ======================================================

subtitle("Review Score Distribution")

review_distribution = (
    df.sort_values("review_score")
)

print(review_distribution)

export_csv(review_distribution, "review_distribution.csv")


# ======================================================
# TOTAL REVIEWS
# ======================================================

subtitle("Overall Reviews")

total_reviews = df["total_reviews"].sum()

print(f"Total Reviews : {total_reviews:,}")


# ======================================================
# MOST COMMON REVIEW SCORE
# ======================================================

subtitle("Most Common Rating")

most_common = df.loc[df["total_reviews"].idxmax()]

print(most_common)


# ======================================================
# LEAST COMMON REVIEW SCORE
# ======================================================

subtitle("Least Common Rating")

least_common = df.loc[df["total_reviews"].idxmin()]

print(least_common)


# ======================================================
# AVERAGE ORDER VALUE
# ======================================================

subtitle("Average Order Value by Rating")

order_value = (
    df[["review_score", "average_order_value"]]
    .sort_values("review_score")
)

print(order_value)

export_csv(order_value, "average_order_value_by_rating.csv")


# ======================================================
# AVERAGE FREIGHT
# ======================================================

subtitle("Average Freight by Rating")

freight = (
    df[["review_score", "average_freight"]]
    .sort_values("review_score")
)

print(freight)

export_csv(freight, "average_freight_by_rating.csv")


# ======================================================
# DELIVERY PERFORMANCE
# ======================================================

subtitle("Average Delivery Days by Rating")

delivery = (
    df[["review_score", "average_delivery_days"]]
    .sort_values("review_score")
)

print(delivery)

export_csv(delivery, "delivery_days_by_rating.csv")


# ======================================================
# POSITIVE VS NEGATIVE REVIEWS
# ======================================================

subtitle("Positive vs Negative Reviews")

positive = df[df["review_score"] >= 4]["total_reviews"].sum()

negative = df[df["review_score"] <= 2]["total_reviews"].sum()

neutral = df[df["review_score"] == 3]["total_reviews"].sum()

print(f"Positive Reviews : {positive:,}")

print(f"Neutral Reviews  : {neutral:,}")

print(f"Negative Reviews : {negative:,}")


# ======================================================
# PERCENTAGE BREAKDOWN
# ======================================================

subtitle("Review Percentage")

print(f"Positive : {(positive/total_reviews)*100:.2f}%")

print(f"Neutral  : {(neutral/total_reviews)*100:.2f}%")

print(f"Negative : {(negative/total_reviews)*100:.2f}%")


# ======================================================
# BUSINESS INSIGHTS
# ======================================================

subtitle("Business Insights")

print(f"Total Reviews                 : {total_reviews:,}")

print(f"Average Order Value           : ${df['average_order_value'].mean():,.2f}")

print(f"Average Freight               : ${df['average_freight'].mean():,.2f}")

print(f"Average Delivery Days         : {df['average_delivery_days'].mean():.2f}")

print(f"Most Common Rating            : {most_common['review_score']}")

print(f"Highest Rated Customers spend : ${df.loc[df['review_score']==5,'average_order_value'].iloc[0]:,.2f}")

print(f"Lowest Rated Customers spend  : ${df.loc[df['review_score']==1,'average_order_value'].iloc[0]:,.2f}")


print("\nKey Findings")

print("• Rating 5 dominates customer feedback.")

print("• Faster deliveries generally receive better ratings.")

print("• Higher-rated customers tend to have slightly higher average order values.")

print("• Freight cost remains relatively consistent across all ratings.")

print("• Improving delivery speed is likely to improve customer satisfaction.")


print("\nReview Analysis Completed Successfully!")