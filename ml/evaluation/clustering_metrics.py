from sklearn.metrics import silhouette_score


def evaluate_clusters(data, labels):
    """
    Calculate and display the Silhouette Score.

    Parameters:
        data : array-like
            Scaled feature matrix.

        labels : array-like
            Cluster labels predicted by the model.
    """

    score = silhouette_score(data, labels)

    print("\nClustering Metrics")
    print("-" * 30)
    print(f"Silhouette Score : {score:.4f}")

    return score