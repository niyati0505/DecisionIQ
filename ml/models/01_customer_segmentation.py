import os
import sys

# ==========================================================
# PROJECT PATHS
# ==========================================================

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(CURRENT_DIR)
PROJECT_ROOT = os.path.dirname(ML_DIR)

# Add python folder
sys.path.append(os.path.join(PROJECT_ROOT, "python"))

# Add ml folder
sys.path.append(ML_DIR)

# ==========================================================
# IMPORTS
# ==========================================================

import pandas as pd
from sklearn.cluster import KMeans

from utils.database import load_view
from utils.constants import ML_CUSTOMER_SEGMENTATION_VIEW

from preprocessing.preprocessing import (
    fill_missing,
    scale_dataframe
)

from evaluation.clustering_metrics import evaluate_clusters

from ml_utils.model_saver import save_model
from ml_utils.ml_charts import (
    save_elbow_curve,
    save_cluster_plot
)
# ==========================================================
# LOAD DATA
# ==========================================================

print("=" * 60)
print("CUSTOMER SEGMENTATION")
print("=" * 60)

customers = load_view(ML_CUSTOMER_SEGMENTATION_VIEW)

print("\nDataset Loaded Successfully!\n")

print(customers.head())

print("\nDataset Shape:", customers.shape)


# ==========================================================
# DATA PREPROCESSING
# ==========================================================

customers = fill_missing(customers)

print("\nMissing Values Handled Successfully")


# ==========================================================
# FEATURE SELECTION
# ==========================================================

X = customers[
    [
        "total_spent",
        "average_order_value",
        "max_order_value",
        "min_order_value",
        "average_review_score",
        "average_delivery_days",
        "average_freight"
    ]
]

print("\nSelected Features")

print(X.head())


# ==========================================================
# FEATURE SCALING
# ==========================================================

scaled_data, scaler = scale_dataframe(X)

print("\nData Scaling Completed")


# ==========================================================
# ELBOW METHOD
# ==========================================================

print("\nCalculating Elbow Method...\n")

inertia = []

for k in range(2, 11):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(scaled_data)

    inertia.append(model.inertia_)

print("-" * 35)
print("Elbow Method Results")
print("-" * 35)

for cluster, value in zip(range(2, 11), inertia):

    print(f"{cluster} Clusters : {value:.2f}")

print("\nChoose the optimal number of clusters based on the elbow point.")

# ==========================================================
# SAVE ELBOW CURVE
# ==========================================================

chart_path = os.path.join(
    PROJECT_ROOT,
    "images",
    "ml",
    "elbow_curve.png"
)

save_elbow_curve(
    inertia,
    chart_path
)
# ==========================================================
# FINAL MODEL
# ==========================================================

print("\n" + "=" * 60)
print("TRAINING FINAL MODEL")
print("=" * 60)

NUM_CLUSTERS = 4

final_model = KMeans(
    n_clusters=NUM_CLUSTERS,
    random_state=42,
    n_init=10
)

labels = final_model.fit_predict(scaled_data)

print(f"\nModel trained successfully with {NUM_CLUSTERS} clusters.")

# ==========================================================
# MODEL EVALUATION
# ==========================================================

print("\n" + "=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

score = evaluate_clusters(
    scaled_data,
    labels
)

print(f"\nFinal Silhouette Score : {score:.4f}")

# ==========================================================
# SAVE MODEL
# ==========================================================

save_model(
    final_model,
    "customer_segmentation"
)

print("\nModel Saved Successfully!")

# ==========================================================
# ASSIGN CLUSTERS
# ==========================================================

customers["cluster"] = labels

cluster_names = {
    0: "At-Risk Customers",
    1: "Regular Customers",
    2: "Premium Customers",
    3: "High Value Customers"
}

customers["customer_segment"] = customers["cluster"].map(cluster_names)

print("\nCluster Distribution")

print(customers["customer_segment"].value_counts())

# ==========================================================
# PCA CLUSTER VISUALIZATION
# ==========================================================

cluster_plot_path = os.path.join(
    PROJECT_ROOT,
    "images",
    "ml",
    "customer_clusters.png"
)

save_cluster_plot(
    scaled_data,
    labels,
    cluster_plot_path
)


# ==========================================================
# CLUSTER SUMMARY
# ==========================================================

cluster_summary = (
    customers
    .groupby("cluster")
    .agg(
        customers=("customer_id", "count"),
        avg_orders=("total_orders", "mean"),
        avg_spent=("total_spent", "mean"),
        avg_order_value=("average_order_value", "mean"),
        avg_review=("average_review_score", "mean"),
        avg_delivery_days=("average_delivery_days", "mean")
    )
    .round(2)
)

print("\n")
print("="*70)
print("CLUSTER SUMMARY")
print("="*70)

print(cluster_summary)

summary_path = os.path.join(
    PROJECT_ROOT,
    "reports",
    "predictions",
    "cluster_summary.csv"
)

cluster_summary.reset_index().to_csv(
    summary_path,
    index=False
)

print(f"\nCluster Summary Saved:\n{summary_path}")


# ==========================================================
# EXPORT RESULTS
# ==========================================================
customers = customers[
    [
        "customer_id",
        "customer_segment",
        "cluster",
        "total_orders",
        "total_spent",
        "average_order_value",
        "average_review_score",
        "average_delivery_days"
    ]
]

segments_path = os.path.join(
    PROJECT_ROOT,
    "reports",
    "predictions",
    "customer_segments.csv"
)

customers.to_csv(
    segments_path,
    index=False
)

print(f"\nCustomer Segments Saved:\n{segments_path}")

print("\n" + "=" * 60)
print("CUSTOMER SEGMENTATION COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nGenerated Files:")

print("✔ customer_segmentation.pkl")
print("✔ customer_segments.csv")
print("✔ cluster_summary.csv")
print("✔ elbow_curve.png")
print("✔ customer_clusters.png")