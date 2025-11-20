'''
What This Module Does
- Flags critical vitals using clinical-style rules.
- Adds ML-based risk score thresholds for hybrid alerting.
- Returns a readable string for dashboard display (e.g., "Low SpO₂ | ⚠️ High ML Risk").
- Keeps logic centralized and easy to extend (e.g., add respiratory rate or trend-based alerts).

'''

def check_alerts(row):
    """
    Determine alert level based on vitals and ML risk score.
    Returns a string label for dashboard display.
    """
    alerts = []

    # Rule-based thresholds
    if row["spo2"] < 90:
        alerts.append("Low SpO₂")
    if row["heart_rate"] > 130 or row["heart_rate"] < 50:
        alerts.append("Abnormal HR")
    if row["systolic_bp"] > 170 or row["systolic_bp"] < 90:
        alerts.append("BP Critical")
    if row["temperature"] > 39.5 or row["temperature"] < 35.0:
        alerts.append("Temp Alert")

    # ML-based risk score
    if row["risk_score"] >= 0.8:
        alerts.append("⚠️ High ML Risk")
    elif row["risk_score"] >= 0.5:
        alerts.append("Moderate ML Risk")

    if alerts:
        return " | ".join(alerts)
    else:
        return "✅ Stable"
