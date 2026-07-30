import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(CURRENT_DIR)
PROJECT_ROOT = os.path.dirname(ML_DIR)

sys.path.append(os.path.join(PROJECT_ROOT, "python"))
sys.path.append(ML_DIR)

import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

from utils.database import load_view
from utils.constants import ML_DELIVERY_DELAY_VIEW

from preprocessing.preprocessing import fill_missing

from evaluation.classification_metrics import evaluate_classifier

from ml_utils.model_saver import save_model

from ml_utils.ml_charts import (
    save_confusion_matrix,
    save_roc_curve,
    save_feature_importance
)


def main():

    print("=" * 60)
    print("        DELIVERY DELAY PREDICTION")
    print("=" * 60)

    # ---------------------------------------------------------
    # Load Dataset
    # ---------------------------------------------------------

    delivery = load_view(
        ML_DELIVERY_DELAY_VIEW
    )

    print(f"\nDataset Shape : {delivery.shape}")

    # ---------------------------------------------------------
    # Handle Missing Values
    # ---------------------------------------------------------

    delivery = fill_missing(delivery)

    # ---------------------------------------------------------
    # Drop ID Columns
    # ---------------------------------------------------------

    delivery.drop(
        columns=[
            "order_id",
            "customer_id"
        ],
        inplace=True
    )

    # ---------------------------------------------------------
    # Features and Target
    # ---------------------------------------------------------

    X = delivery.drop(
        columns=["delayed"]
    )

    y = delivery["delayed"]

    print("\nFeatures Used\n")

    for column in X.columns:
        print(column)

    # ---------------------------------------------------------
    # Train Test Split
    # ---------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(

        X,
        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )

    print(f"\nTraining Samples : {len(X_train)}")
    print(f"Testing Samples  : {len(X_test)}")

    # ---------------------------------------------------------
    # Train Model
    # ---------------------------------------------------------

    model = RandomForestClassifier(

        n_estimators=300,

        max_depth=10,

        random_state=42

    )

    model.fit(

        X_train,

        y_train

    )

    print("\nModel Training Completed")
        # ---------------------------------------------------------
    # Model Evaluation
    # ---------------------------------------------------------

    predictions = evaluate_classifier(
        model,
        X_test,
        y_test
    )

    # Since evaluate_classifier() returns only predictions,
    # compute these separately for charts.

    from sklearn.metrics import confusion_matrix

    probabilities = model.predict_proba(X_test)[:, 1]

    cm = confusion_matrix(
        y_test,
        predictions
    )

    # ---------------------------------------------------------
    # Create Output Directories
    # ---------------------------------------------------------

    image_dir = os.path.join(
        PROJECT_ROOT,
        "images",
        "ml"
    )

    report_dir = os.path.join(
        PROJECT_ROOT,
        "reports",
        "predictions"
    )

    os.makedirs(
        image_dir,
        exist_ok=True
    )

    os.makedirs(
        report_dir,
        exist_ok=True
    )

    # ---------------------------------------------------------
    # Save Prediction Report
    # ---------------------------------------------------------

    prediction_df = pd.DataFrame({

        "Actual": y_test.values,

        "Predicted": predictions,

        "Prediction_Result": [

            "Correct" if a == b else "Incorrect"

            for a, b in zip(
                y_test,
                predictions
            )

        ]

    })

    prediction_df.to_csv(

        os.path.join(

            report_dir,

            "delivery_delay_predictions.csv"

        ),

        index=False

    )

    print("\nPrediction Report Saved")

    # ---------------------------------------------------------
    # Feature Importance
    # ---------------------------------------------------------

    importance_df = pd.DataFrame({

        "Feature": X.columns,

        "Importance": model.feature_importances_

    })

    importance_df = importance_df.sort_values(

        by="Importance",

        ascending=False

    )

    importance_df.to_csv(

        os.path.join(

            report_dir,

            "delivery_delay_feature_importance.csv"

        ),

        index=False

    )

    print("Feature Importance Saved")

    # ---------------------------------------------------------
    # Generate Charts
    # ---------------------------------------------------------

    save_confusion_matrix(

        cm,

        os.path.join(

            image_dir,

            "delivery_delay_confusion_matrix.png"

        )

    )

    save_roc_curve(

        y_test,

        probabilities,

        os.path.join(

            image_dir,

            "delivery_delay_roc_curve.png"

        )

    )

    save_feature_importance(

        importance_df,

        os.path.join(

            image_dir,

            "delivery_delay_feature_importance.png"

        )

    )

    print("\nCharts Generated Successfully")

    # ---------------------------------------------------------
    # Save Model
    # ---------------------------------------------------------

    save_model(

        model,

        "delivery_delay_prediction_model"

    )

    print("\nModel Saved Successfully")
        # ---------------------------------------------------------
    # Save Model Summary
    # ---------------------------------------------------------

    summary = pd.DataFrame({

        "Metric": [

            "Dataset Rows",
            "Dataset Columns",
            "Training Samples",
            "Testing Samples",
            "Model"

        ],

        "Value": [

            len(delivery),

            delivery.shape[1],

            len(X_train),

            len(X_test),

            "Random Forest Classifier"

        ]

    })

    summary.to_csv(

        os.path.join(

            report_dir,

            "delivery_delay_model_summary.csv"

        ),

        index=False

    )

    print("\nModel Summary Saved")

    # ---------------------------------------------------------
    # Console Summary
    # ---------------------------------------------------------

    print("\n" + "=" * 60)
    print("DELIVERY DELAY PREDICTION COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print(f"Dataset Shape      : {delivery.shape}")
    print(f"Training Samples   : {len(X_train)}")
    print(f"Testing Samples    : {len(X_test)}")

    print("\nGenerated Reports")
    print("-" * 40)

    print("✔ delivery_delay_predictions.csv")
    print("✔ delivery_delay_feature_importance.csv")
    print("✔ delivery_delay_model_summary.csv")

    print("\nGenerated Charts")
    print("-" * 40)

    print("✔ delivery_delay_confusion_matrix.png")
    print("✔ delivery_delay_roc_curve.png")
    print("✔ delivery_delay_feature_importance.png")

    print("\nSaved Model")
    print("-" * 40)

    print("✔ delivery_delay_prediction_model.pkl")

    print("\nProject Path")
    print("-" * 40)

    print(PROJECT_ROOT)

    print("=" * 60)


if __name__ == "__main__":

    try:

        main()

    except Exception as e:

        print("\nDelivery Delay Prediction Failed")
        print(e)