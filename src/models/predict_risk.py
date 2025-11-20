'''
What This Module Does
- Loads a trained classifier and scaler (e.g., from train_model.py)
- Accepts a DataFrame of vitals
- Outputs:
- risk_score: probability of deterioration
- risk_level: binned into Low, Moderate, High

'''
import pandas as pd
import joblib
import os

# Load model and scaler once
MODEL_PATH = os.getenv("MODEL_PATH", "models/risk_model.pkl")
SCALER_PATH = os.getenv("SCALER_PATH", "models/scaler.pkl")

try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
except FileNotFoundError:
    raise RuntimeError("Model or scaler file not found. Train the model first.")

# Features expected by the model
FEATURE_COLS = [
    "heart_rate", "systolic_bp", "diastolic_bp",
    "spo2", "resp_rate", "temperature"
]

def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Extract and scale features for prediction."""
    X = df[FEATURE_COLS].copy()
    X_scaled = scaler.transform(X)
    return pd.DataFrame(X_scaled, columns=FEATURE_COLS)

def predict_risk(df: pd.DataFrame) -> pd.DataFrame:
    """Add risk score predictions to the input DataFrame."""
    X_scaled = preprocess(df)
    risk_scores = model.predict_proba(X_scaled)[:, 1]  # Probability of class 1
    df["risk_score"] = risk_scores.round(3)
    df["risk_level"] = pd.cut(
        df["risk_score"],
        bins=[0, 0.3, 0.7, 1.0],
        labels=["Low", "Moderate", "High"]
    )
    return df

# Example usage
if __name__ == "__main__":
    sample = pd.DataFrame([{
        "heart_rate": 120,
        "systolic_bp": 145,
        "diastolic_bp": 95,
        "spo2": 91,
        "resp_rate": 24,
        "temperature": 38.2
    }])
    result = predict_risk(sample)
    print(result[["risk_score", "risk_level"]])
