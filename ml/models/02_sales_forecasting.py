import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(CURRENT_DIR)
PROJECT_ROOT = os.path.dirname(ML_DIR)

sys.path.append(os.path.join(PROJECT_ROOT, "python"))
sys.path.append(ML_DIR)

import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

from utils.database import load_view
from utils.constants import ML_SALES_FORECASTING_VIEW

from preprocessing.preprocessing import fill_missing

from evaluation.regression_metrics import evaluate_regression

from ml_utils.model_saver import save_model

from ml_utils.ml_charts import (
    save_actual_vs_predicted,
    save_forecast_plot,
    save_feature_importance,
    save_residual_plot
)


def main():

    print("=" * 60)
    print("             SALES FORECASTING")
    print("=" * 60)

    # ---------------------------------------------------------
    # Load Dataset
    # ---------------------------------------------------------

    sales = load_view(
        ML_SALES_FORECASTING_VIEW
    )

    print(f"\nDataset Shape : {sales.shape}")

    # ---------------------------------------------------------
    # Data Cleaning
    # ---------------------------------------------------------

    sales = fill_missing(sales)

    sales["sales_month"] = pd.to_datetime(
        sales["sales_month"]
    )

    # ---------------------------------------------------------
    # Feature Engineering
    # ---------------------------------------------------------

    sales["year"] = sales["sales_month"].dt.year

    sales["month"] = sales["sales_month"].dt.month

    sales["quarter"] = sales["sales_month"].dt.quarter

    # ---------------------------------------------------------
    # Remove Highly Correlated Feature
    # ---------------------------------------------------------

    if "total_customers" in sales.columns:

        sales.drop(
            columns=["total_customers"],
            inplace=True
        )

    # ---------------------------------------------------------
    # Remove Date Column
    # ---------------------------------------------------------

    sales.drop(
        columns=["sales_month"],
        inplace=True
    )

    # ---------------------------------------------------------
    # Features and Target
    # ---------------------------------------------------------

    X = sales.drop(
        columns=["total_sales"]
    )

    y = sales["total_sales"]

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

        shuffle=False
    )

    print("\nTraining Samples :", len(X_train))

    print("Testing Samples  :", len(X_test))

    # ---------------------------------------------------------
    # Model Training
    # ---------------------------------------------------------

    model = RandomForestRegressor(

        n_estimators=300,

        max_depth=10,

        random_state=42
    )

    model.fit(

        X_train,

        y_train

    )

    print("\nModel Training Completed.")

        # ---------------------------------------------------------
    # Model Evaluation
    # ---------------------------------------------------------

    predictions = evaluate_regression(

        model,

        X_test,

        y_test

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

        "Actual Sales": y_test.values,

        "Predicted Sales": predictions,

        "Residual": y_test.values - predictions

    })

    prediction_file = os.path.join(

        report_dir,

        "sales_predictions.csv"

    )

    prediction_df.to_csv(

        prediction_file,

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

    importance_file = os.path.join(

        report_dir,

        "sales_feature_importance.csv"

    )

    importance_df.to_csv(

        importance_file,

        index=False

    )

    # ---------------------------------------------------------
    # Save Charts
    # ---------------------------------------------------------

    save_actual_vs_predicted(

        y_test,

        predictions,

        os.path.join(

            image_dir,

            "actual_vs_predicted.png"

        )

    )

    save_forecast_plot(

        y_test,

        predictions,

        os.path.join(

            image_dir,

            "sales_forecast.png"

        )

    )

    save_feature_importance(

        importance_df,

        os.path.join(

            image_dir,

            "feature_importance.png"

        )

    )

    residuals = y_test.values - predictions

    save_residual_plot(

        residuals,

        os.path.join(

            image_dir,

            "residual_plot.png"

        )

    )

    print("\nCharts Generated Successfully")

    # ---------------------------------------------------------
    # Save Model
    # ---------------------------------------------------------

    save_model(

        model,

        "sales_forecasting_model"

    )
    print("\nModel Saved Successfully.")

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

            len(sales),

            sales.shape[1],

            len(X_train),

            len(X_test),

            "Random Forest Regressor"

        ]

    })

    summary.to_csv(

        os.path.join(

            report_dir,

            "sales_model_summary.csv"

        ),

        index=False

    )

    # ---------------------------------------------------------
    # Console Summary
    # ---------------------------------------------------------

    print("\n" + "=" * 60)
    print("SALES FORECASTING COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print(f"Dataset Shape      : {sales.shape}")
    print(f"Training Samples   : {len(X_train)}")
    print(f"Testing Samples    : {len(X_test)}")

    print("\nGenerated Reports")

    print("--------------------------------------------")

    print("✔ sales_predictions.csv")

    print("✔ sales_feature_importance.csv")

    print("✔ sales_model_summary.csv")

    print("\nGenerated Charts")

    print("--------------------------------------------")

    print("✔ actual_vs_predicted.png")

    print("✔ sales_forecast.png")

    print("✔ feature_importance.png")

    print("✔ residual_plot.png")

    print("\nSaved Model")

    print("--------------------------------------------")

    print("✔ sales_forecasting_model.pkl")

    print("\nProject Path")

    print("--------------------------------------------")

    print(PROJECT_ROOT)

    print("=" * 60)


if __name__ == "__main__":

    try:

        main()

    except Exception as e:

        print("\nSales Forecasting Failed")

        print(e)