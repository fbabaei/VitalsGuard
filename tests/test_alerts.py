'''
What This Test Suite Covers
- Stable patient returns "✅ Stable"
- ML risk score triggers correct alert
- Rule-based vitals trigger appropriate flags
- Combined alerts are concatenated correctly

make test
    or
pytest tests/test_alerts.py

'''

import pandas as pd
from src.alerts.alert_logic import check_alerts

def test_stable_patient():
    """Patient with normal vitals and low risk should return '✅ Stable'."""
    row = pd.Series({
        "heart_rate": 75,
        "systolic_bp": 120,
        "spo2": 98,
        "temperature": 36.8,
        "risk_score": 0.1
    })
    alert = check_alerts(row)
    assert alert == "✅ Stable", f"Unexpected alert: {alert}"

def test_high_ml_risk():
    """Patient with high ML risk should trigger ML alert."""
    row = pd.Series({
        "heart_rate": 85,
        "systolic_bp": 130,
        "spo2": 95,
        "temperature": 37.0,
        "risk_score": 0.85
    })
    alert = check_alerts(row)
    assert "⚠️ High ML Risk" in alert, f"Missing ML risk alert: {alert}"

def test_rule_based_alerts():
    """Patient with critical vitals should trigger rule-based alerts."""
    row = pd.Series({
        "heart_rate": 140,
        "systolic_bp": 180,
        "spo2": 88,
        "temperature": 39.6,
        "risk_score": 0.3
    })
    alert = check_alerts(row)
    assert "Low SpO₂" in alert
    assert "Abnormal HR" in alert
    assert "BP Critical" in alert
    assert "Temp Alert" in alert

def test_combined_alerts():
    """Patient with both rule-based and ML alerts should show all."""
    row = pd.Series({
        "heart_rate": 135,
        "systolic_bp": 175,
        "spo2": 89,
        "temperature": 39.2,
        "risk_score": 0.82
    })
    alert = check_alerts(row)
    assert "Low SpO₂" in alert
    assert "⚠️ High ML Risk" in alert
