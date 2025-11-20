# VitalsGuard
VitalsGuard ER patient monitoring project, Real-Time ER Patient Monitoring and Risk Prediction

## Objective
Build a lightweight system that ingests real-time vital signs from ER patients and flags potential deterioration using ML-based risk scoring. The goal is to assist clinicians with early warnings and visual summaries.

## Core Components
### 1. Data Simulation or Integration
- Simulate patient vitals: heart rate, blood pressure, SpO₂, respiratory rate, temperature.
- Optionally ingest real-time data via mock APIs or CSV streams.
### 2. ML Risk Scoring Model
- Train a model to predict risk of deterioration (e.g., sepsis, cardiac arrest) using historical vitals.
- Use logistic regression, random forest, or XGBoost for interpretability.
- Label data using thresholds or synthetic events.
### 3. Streamlit Dashboard
- Real-time vitals panel per patient.
- Risk score visualization (e.g., color-coded severity).
- Alert timeline and patient history summary.
### 4. Alerting Logic
- Rule-based + ML hybrid: trigger alerts when vitals cross thresholds or ML risk > 0.8.
- Optional: integrate with Twilio or email for alert dispatch.



