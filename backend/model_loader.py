from pathlib import Path
import joblib

# DecisionIQ project root
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "ml" / "saved_models" / "sales_forecasting_model.pkl"

print("Loading model from:", MODEL_PATH)

sales_model = joblib.load(MODEL_PATH)