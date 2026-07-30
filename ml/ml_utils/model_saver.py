import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "saved_models")

os.makedirs(MODEL_DIR, exist_ok=True)


def save_model(model, filename):
    """
    Save trained ML model.
    """

    path = os.path.join(
        MODEL_DIR,
        filename + ".pkl"
    )

    joblib.dump(model, path)

    print(f"Model saved successfully: {filename}.pkl")