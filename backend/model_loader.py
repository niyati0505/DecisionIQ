import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "saved_models",
    "sales_forecasting_model.pkl"
)

sales_model = joblib.load(MODEL_PATH)