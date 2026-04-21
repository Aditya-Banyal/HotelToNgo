# in this we are predicting the outcome based on our saved model in the joblib 

import joblib
import numpy as np
from pathlib import Path

_MODEL = None
_LE_TYPE = None
_LE_WEATHER = None

MODEL_PATH = Path("ml_models") / "surplus_model.pkl"
LE_TYPE_PATH = Path("ml_models") / "le_type.pkl"
LE_WEATHER_PATH = Path("ml_models") / "le_weather.pkl"

def _load_encoders():
    global _LE_TYPE, _LE_WEATHER
    if _LE_TYPE is None and LE_TYPE_PATH.exists():
        _LE_TYPE = joblib.load(str(LE_TYPE_PATH))
    if _LE_WEATHER is None and LE_WEATHER_PATH.exists():
        _LE_WEATHER = joblib.load(str(LE_WEATHER_PATH))

def _load_model():
    global _MODEL
    if _MODEL is None and MODEL_PATH.exists():
        _MODEL = joblib.load(str(MODEL_PATH))

def get_restaurant_types():
    """Return the list of restaurant types from encoder file (fresh load)."""
    if LE_TYPE_PATH.exists():
        le = joblib.load(str(LE_TYPE_PATH))
        return list(getattr(le, 'classes_', []))
    return []

def get_weather_conditions():
    """Return the list of weather condition labels from encoder file (fresh load)."""
    if LE_WEATHER_PATH.exists():
        le = joblib.load(str(LE_WEATHER_PATH))
        return list(getattr(le, 'classes_', []))
    # fallback common conditions
    return ["Heavy Rain", "Light Rain", "Overcast", "Partly Cloudy", "Sunny"]

def predict_surplus(data):
    """Predict surplus plates using the saved model and encoders.

    This function lazily loads encoders and model so a retrain can replace files
    without restarting the Flask process.
    """
    _load_encoders()
    _load_model()

    if _LE_TYPE is None or _LE_WEATHER is None or _MODEL is None:
        raise RuntimeError("Model or encoders are not available. Run training first.")

    # transform categorical fields
    rtype = _LE_TYPE.transform([data["restaurant_type"]])[0]
    weather = _LE_WEATHER.transform([data.get("weather_condition")])[0]

    features = np.array([[
        data["day_of_week"],
        data["is_weekend"],
        data["is_holiday"],
        weather,
        rtype,
        data["avg_customers"],
        data["historical_waste"]
    ]])

    return round(float(_MODEL.predict(features)[0]), 2)