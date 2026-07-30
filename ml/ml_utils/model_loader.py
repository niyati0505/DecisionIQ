import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "saved_models")


def load_model(filename):
    """
    Load trained model.
    """

    path = os.path.join(
        MODEL_DIR,
        filename + ".pkl"
    )

    return joblib.load(path)