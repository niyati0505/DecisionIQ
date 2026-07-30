import os

import matplotlib.pyplot as plt


def save_elbow_curve(inertia, output_path):
    """
    Save Elbow Curve.
    """

    plt.figure(figsize=(8, 5))

    plt.plot(
        range(2, len(inertia) + 2),
        inertia,
        marker="o",
        linewidth=2
    )

    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters")
    plt.ylabel("Inertia")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Elbow curve saved to:\n{output_path}")

from sklearn.decomposition import PCA


def save_cluster_plot(data, labels, output_path):
    """
    Visualize customer clusters using PCA.
    """

    pca = PCA(n_components=2)

    reduced_data = pca.fit_transform(data)

    plt.figure(figsize=(9, 6))

    scatter = plt.scatter(
        reduced_data[:, 0],
        reduced_data[:, 1],
        c=labels,
        cmap="viridis",
        s=20,
        alpha=0.7
    )

    plt.title("Customer Segmentation using PCA")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")

    plt.colorbar(scatter, label="Cluster")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Cluster plot saved to:\n{output_path}")

def save_actual_vs_predicted(actual, predicted, output_path):

    plt.figure(figsize=(8, 5))

    plt.scatter(
        actual,
        predicted,
        alpha=0.7
    )

    plt.xlabel("Actual Sales")
    plt.ylabel("Predicted Sales")

    plt.title("Actual vs Predicted Sales")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Actual vs Predicted plot saved to:\n{output_path}")

def save_forecast_plot(actual, predicted, output_path):

    plt.figure(figsize=(10, 5))

    plt.plot(
        actual.values,
        label="Actual",
        linewidth=2
    )

    plt.plot(
        predicted,
        label="Predicted",
        linewidth=2
    )

    plt.title("Sales Forecast")

    plt.xlabel("Test Samples")

    plt.ylabel("Sales")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(output_path, dpi=300)

    plt.close()

    print(f"Forecast plot saved to:\n{output_path}")

def save_feature_importance(importance_df, save_path):

    plt.figure(figsize=(10, 6))

    plt.barh(
        importance_df["Feature"],
        importance_df["Importance"]
    )

    plt.xlabel("Importance")
    plt.ylabel("Feature")
    plt.title("Feature Importance")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"Feature Importance Chart Saved : {os.path.basename(save_path)}"
    )

def save_residual_plot(residuals, save_path):

    plt.figure(figsize=(8, 6))

    plt.scatter(
        range(len(residuals)),
        residuals
    )

    plt.axhline(
        y=0,
        linestyle="--"
    )

    plt.xlabel("Observation")
    plt.ylabel("Residual")

    plt.title("Residual Plot")

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"Residual Plot Saved : {os.path.basename(save_path)}"
    )

from sklearn.metrics import ConfusionMatrixDisplay

def save_confusion_matrix(cm, save_path):

    plt.figure(figsize=(6, 6))

    display = ConfusionMatrixDisplay(confusion_matrix=cm)

    display.plot()

    plt.title("Confusion Matrix")

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"Confusion Matrix Saved : {os.path.basename(save_path)}"
    )

from sklearn.metrics import roc_curve

def save_roc_curve(y_test, probabilities, save_path):

    fpr, tpr, _ = roc_curve(
        y_test,
        probabilities
    )

    plt.figure(figsize=(8, 6))

    plt.plot(
        fpr,
        tpr,
        label="ROC Curve"
    )

    plt.plot(
        [0, 1],
        [0, 1],
        linestyle="--"
    )

    plt.xlabel("False Positive Rate")

    plt.ylabel("True Positive Rate")

    plt.title("ROC Curve")

    plt.legend()

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"ROC Curve Saved : {os.path.basename(save_path)}"
    )

def save_customer_similarity_heatmap(similarity_matrix, save_path):

    plt.figure(figsize=(10, 8))

    sample = similarity_matrix.head(20)

    plt.imshow(
        sample,
        aspect="auto"
    )

    plt.colorbar(label="Distance")

    plt.title("Customer Similarity Heatmap")

    plt.xlabel("Nearest Neighbors")

    plt.ylabel("Customers")

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"Customer Similarity Heatmap Saved : {os.path.basename(save_path)}"
    )

def save_top_recommended_products(top_products, save_path):

    plt.figure(figsize=(12, 6))

    plt.bar(

        top_products.index.astype(str),

        top_products.values

    )

    plt.xticks(
        rotation=90
    )

    plt.xlabel("Product ID")

    plt.ylabel("Recommendation Count")

    plt.title("Top 10 Recommended Products")

    plt.tight_layout()

    plt.savefig(save_path)

    plt.close()

    print(
        f"Top Recommended Products Chart Saved : {os.path.basename(save_path)}"
    )