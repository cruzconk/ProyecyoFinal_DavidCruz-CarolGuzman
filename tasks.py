import joblib
import os
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

MODEL = None
MODEL_LOCK = Lock()
EXECUTOR = ThreadPoolExecutor(max_workers=4)

def load_model():
    global MODEL
    if MODEL is None:
        with MODEL_LOCK:
            if MODEL is None:
                model_path = os.path.join(os.path.dirname(__file__), "models", "model.joblib")
                MODEL = joblib.load(model_path)
    return MODEL

def _predict_sync(features):
    model = load_model()
    probability = model.predict_proba([features])[0][1]
    prediction = int(probability >= 0.5)
    return prediction, float(probability)

def submit_prediction(features, timeout=None):
    future = EXECUTOR.submit(_predict_sync, features)
    return future.result(timeout=timeout)
