import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(CURRENT_DIR)
PROJECT_ROOT = os.path.dirname(ML_DIR)

sys.path.append(os.path.join(PROJECT_ROOT, "python"))
sys.path.append(ML_DIR)

import pandas as pd
import numpy as np

from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

from utils.database import load_view
from utils.constants import ML_PRODUCT_RECOMMENDATION_VIEW

from preprocessing.preprocessing import fill_missing

from ml_utils.model_saver import save_model


def main():

    print("=" * 60)
    print("        PRODUCT RECOMMENDATION SYSTEM")
    print("=" * 60)

    # -----------------------------------------------------
    # Load Dataset
    # -----------------------------------------------------

    recommendation = load_view(
        ML_PRODUCT_RECOMMENDATION_VIEW
    )

    print(f"\nDataset Shape : {recommendation.shape}")

    # -----------------------------------------------------
    # Handle Missing Values
    # -----------------------------------------------------

    recommendation = fill_missing(
        recommendation
    )

    # -----------------------------------------------------
    # Encode Customers & Products
    # -----------------------------------------------------

    customer_codes = recommendation[
        "customer_unique_id"
    ].astype("category")

    product_codes = recommendation[
        "product_id"
    ].astype("category")

    recommendation["customer_index"] = (
        customer_codes.cat.codes
    )

    recommendation["product_index"] = (
        product_codes.cat.codes
    )

    customer_lookup = dict(
        enumerate(customer_codes.cat.categories)
    )

    product_lookup = dict(
        enumerate(product_codes.cat.categories)
    )

    customer_reverse_lookup = {
        v: k for k, v in customer_lookup.items()
    }

    product_reverse_lookup = {
        v: k for k, v in product_lookup.items()
    }

    print(
        f"\nCustomers : {len(customer_lookup)}"
    )

    print(
        f"Products  : {len(product_lookup)}"
    )

    # -----------------------------------------------------
    # Build Sparse Interaction Matrix
    # -----------------------------------------------------

    interaction_matrix = csr_matrix(

        (

            recommendation["purchase_count"],

            (

                recommendation["customer_index"],

                recommendation["product_index"]

            )

        ),

        shape=(

            len(customer_lookup),

            len(product_lookup)

        )

    )

    print("\nSparse Matrix Created")
    print(interaction_matrix.shape)

    # -----------------------------------------------------
    # Train KNN Model
    # -----------------------------------------------------

    model = NearestNeighbors(

        metric="cosine",

        algorithm="brute",

        n_neighbors=6

    )

    model.fit(
        interaction_matrix
    )

    print("\nKNN Model Trained Successfully")

    # -----------------------------------------------------
    # Find Similar Customers
    # -----------------------------------------------------

    distances, indices = model.kneighbors(
        interaction_matrix
    )

    print("Nearest Neighbors Computed")
        # -----------------------------------------------------
    # Generate Recommendations
    # -----------------------------------------------------

    recommendations = []

    similarity_records = []

    interaction_csr = interaction_matrix.tocsr()

    for customer_idx in range(interaction_matrix.shape[0]):

        customer_id = customer_lookup[customer_idx]

        # Products already purchased
        purchased_products = set(
            interaction_csr[customer_idx].indices
        )

        neighbor_indices = indices[customer_idx][1:]
        neighbor_distances = distances[customer_idx][1:]

        product_scores = {}

        for i, neighbor_idx in enumerate(neighbor_indices):

            similarity = 1 - neighbor_distances[i]

            neighbor_customer = customer_lookup[neighbor_idx]

            similarity_records.append({

                "Customer": customer_id,

                "Similar Customer": neighbor_customer,

                "Similarity Score": round(similarity, 4)

            })

            neighbor_products = interaction_csr[
                neighbor_idx
            ].indices

            for product_idx in neighbor_products:

                if product_idx in purchased_products:
                    continue

                product_scores[product_idx] = (
                    product_scores.get(product_idx, 0)
                    + similarity
                )

        # Top 5 Recommendations
        top_products = sorted(

            product_scores.items(),

            key=lambda x: x[1],

            reverse=True

        )[:5]

        for product_idx, score in top_products:

            recommendations.append({

                "Customer": customer_id,

                "Recommended Product": product_lookup[product_idx],

                "Recommendation Score": round(score, 4)

            })

    print("\nRecommendations Generated Successfully")

    # -----------------------------------------------------
    # Convert to DataFrames
    # -----------------------------------------------------

    recommendation_df = pd.DataFrame(
        recommendations
    )

    similarity_df = pd.DataFrame(
        similarity_records
    )

    print("\nRecommendation Preview")

    print(recommendation_df.head())

    print("\nSimilarity Preview")

    print(similarity_df.head())

    # -----------------------------------------------------
    # Create Output Directories
    # -----------------------------------------------------

    report_dir = os.path.join(

        PROJECT_ROOT,

        "reports",

        "predictions"

    )

    image_dir = os.path.join(

        PROJECT_ROOT,

        "images",

        "ml"

    )

    os.makedirs(

        report_dir,

        exist_ok=True

    )

    os.makedirs(

        image_dir,

        exist_ok=True

    )

    # -----------------------------------------------------
    # Save Recommendation CSV
    # -----------------------------------------------------

    recommendation_df.to_csv(

        os.path.join(

            report_dir,

            "product_recommendations.csv"

        ),

        index=False

    )

    print("Recommendation CSV Saved")

    # -----------------------------------------------------
    # Save Similarity CSV
    # -----------------------------------------------------

    similarity_df.to_csv(

        os.path.join(

            report_dir,

            "customer_similarity.csv"

        ),

        index=False

    )

    print("Customer Similarity CSV Saved")
        # -----------------------------------------------------
    # Generate Charts
    # -----------------------------------------------------

    from ml_utils.ml_charts import (
        save_customer_similarity_heatmap,
        save_top_recommended_products
    )

    similarity_matrix = pd.DataFrame(

        distances[:, 1:],

        columns=[
            f"Neighbor_{i}"
            for i in range(1, distances.shape[1])
        ]

    )

    save_customer_similarity_heatmap(

        similarity_matrix,

        os.path.join(

            image_dir,

            "customer_similarity_heatmap.png"

        )

    )

    top_products = (

        recommendation_df[
            "Recommended Product"
        ]

        .value_counts()

        .head(10)

    )

    save_top_recommended_products(

        top_products,

        os.path.join(

            image_dir,

            "top_recommended_products.png"

        )

    )

    print("\nCharts Generated Successfully")

    # -----------------------------------------------------
    # Save Model
    # -----------------------------------------------------

    save_model(

        model,

        "product_recommendation_model"

    )

    print("Model Saved Successfully")

    # -----------------------------------------------------
    # Create Model Summary
    # -----------------------------------------------------

    summary = pd.DataFrame({

        "Metric": [

            "Total Records",

            "Customers",

            "Products",

            "Recommendations Generated",

            "Nearest Neighbors",

            "Algorithm"

        ],

        "Value": [

            len(recommendation),

            len(customer_lookup),

            len(product_lookup),

            len(recommendation_df),

            5,

            "KNN Collaborative Filtering"

        ]

    })

    summary.to_csv(

        os.path.join(

            report_dir,

            "recommendation_model_summary.csv"

        ),

        index=False

    )

    print("Model Summary Saved")

    # -----------------------------------------------------
    # Final Console Output
    # -----------------------------------------------------

    print("\n" + "=" * 60)

    print("PRODUCT RECOMMENDATION COMPLETED SUCCESSFULLY")

    print("=" * 60)

    print(f"Dataset Records      : {len(recommendation)}")
    print(f"Customers            : {len(customer_lookup)}")
    print(f"Products             : {len(product_lookup)}")
    print(f"Recommendations      : {len(recommendation_df)}")

    print("\nGenerated Reports")

    print("-" * 40)

    print("✔ product_recommendations.csv")

    print("✔ customer_similarity.csv")

    print("✔ recommendation_model_summary.csv")

    print("\nGenerated Charts")

    print("-" * 40)

    print("✔ customer_similarity_heatmap.png")

    print("✔ top_recommended_products.png")

    print("\nSaved Model")

    print("-" * 40)

    print("✔ product_recommendation_model.pkl")

    print("\nProject Root")

    print(PROJECT_ROOT)

    print("=" * 60)

if __name__ == "__main__":

    try:

        main()

    except Exception as e:

        print("\nProduct Recommendation Failed")

        print(e)