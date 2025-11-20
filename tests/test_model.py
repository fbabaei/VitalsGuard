'''
What This Test Suite Covers
- Model and scaler file existence
- Output shape and column integrity
- Risk score value range


make test
    or
pytest tests/test_model.py

'''

import pandas as pd
import joblib
import os
from src.models.predict_risk import predict_risk

MODEL_PATH = "models/risk_model.pkl"
SCALER_PATH = "models/scaler.pkl"

def test_model_files_exist():
    """Check if model and scaler files are present."""
    assert os.path.exists(MODEL_PATH), "Model file missing"
    assert os.path.exists(SCALER_PATH), "Scaler file missing"

def test_prediction_output_shape():
    """Ensure prediction adds correct columns and matches input shape."""
    sample = pd.DataFrame([{
        "heart_rate": 110,
        "systolic_bp": 150,
        "diastolic_bp": 95,
        "spo2": 90,
        "resp_rate": 22,
        "temperature": 38.0
    }])
    result = predict_risk(sample)
    assert "risk_score" in result.columns, "Missing risk_score column"
    assert "risk_level" in result.columns, "Missing risk_level column"
    assert len(result) == len(sample), "Output row count mismatch"

def test_risk_score_range():
    """Check that risk scores are between 0 and 1."""
    sample = pd.DataFrame([{
        "heart_rate": 130,
        "systolic_bp": 170,
        "diastolic_bp": 100,
        "spo2": 85,
        "resp_rate": 28,
        "temperature": 39.5
    }])
    result = predict_risk(sample)
    score = result["risk_score"].iloc[0]
    assert 0.0 <= score <= 1.0, f"Risk score out of bounds: {score}"
