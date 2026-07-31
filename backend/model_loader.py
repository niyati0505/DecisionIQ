from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "saved_models" / "sales_forecasting_model.pkl"

print(f"Loading model from: {MODEL_PATH}")

sales_model = joblib.load(MODEL_PATH)