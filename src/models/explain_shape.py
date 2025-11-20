'''
What This Module Does
- Loads your trained model and scaler.
- Uses SHAP’s TreeExplainer to compute feature contributions.
- Supports:
- Waterfall plots for individual patient explanations.
- Programmatic access to SHAP values for dashboard integration.

'''

import pandas as pd
import shap
import joblib
import os
import matplotlib.pyplot as plt

# Paths
MODEL_PATH = os.getenv("MODEL_PATH", "models/risk_model.pkl")
SCALER_PATH = os.getenv("SCALER_PATH", "models/scaler.pkl")

# Features used by the model
FEATURE_COLS = [
    "heart_rate", "systolic_bp", "diastolic_bp",
    "spo2", "resp_rate", "temperature"
]

# Load model and scaler
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

# SHAP explainer (TreeExplainer for RandomForest)
explainer = shap.Explainer(model)

def explain_patient(df: pd.DataFrame, patient_index=0, plot=True):
    """
    Generate SHAP explanation for a single patient.
    Returns SHAP values and optionally displays a force plot.
    """
    X = df[FEATURE_COLS]
    X_scaled = scaler.transform(X)
    shap_values = explainer(X_scaled)

    if plot:
        shap.plots.waterfall(shap_values[patient_index], max_display=6)
        plt.show()

    return shap_values[patient_index]

# Example usage
if __name__ == "__main__":
    sample = pd.DataFrame([{
        "heart_rate": 125,
        "systolic_bp": 160,
        "diastolic_bp": 95,
        "spo2": 89,
        "resp_rate": 26,
        "temperature": 39.1
    }])
    explain_patient(sample)
