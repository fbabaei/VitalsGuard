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


# Module Breakdown
- data/: Simulated or real patient vitals. Use raw/ for input and processed/ for cleaned streams.
- notebooks/: Exploratory analysis and model training workflows.
- src/:
    - ingest/: Simulates or ingests real-time vitals.
    - features/: Feature extraction and transformation.
    - models/: ML model training and inference.
    - alerts/: Hybrid rule + ML alert logic.
    - dashboard/: Streamlit app for real-time monitoring.
- config/: Thresholds for vitals and alert logic.
- tests/: Unit tests for model and alerting logic.
- Dockerfile: Containerization for deployment.
- Makefile: Common commands (e.g., make run, make test).

# VitalsGuard: Real-Time ER Patient Monitoring
VitalsGuard is a lightweight, modular AI/ML system for real-time monitoring of ER patients. It simulates vital signs, predicts deterioration risk using machine learning, and visualizes alerts in a live dashboard — empowering clinicians with early warning signals.

# Features
- Vitals Stream Simulation (heart rate, BP, SpO₂, etc.)
- ML Risk Prediction (Random Forest + Scaler)
- Streamlit Dashboard (real-time vitals + alerts)
- Hybrid Alert Logic (rule-based + ML thresholds)
- Synthetic Label Generator for model training
- Makefile for reproducible workflows

# Project Structure
VitalsGuard/
├── data/               # Raw and processed vitals data
├── notebooks/          # EDA and model training
├── src/
│   ├── ingest/         # Vitals stream simulator
│   ├── features/       # Label generator, feature engineering
│   ├── models/         # Training and inference
│   ├── alerts/         # Alert logic
│   └── dashboard/      # Streamlit app
├── tests/              # Unit tests
├── models/             # Saved model and scaler
├── requirements.txt
├── Makefile
└── README.md



# Quickstart
## 1. Set up environment
make setup

## 2. Simulate and label vitals
make simulate

## 3. Train ML model
make train

## 4. Launch dashboard
make dashboard


# Model Details
- Algorithm: Random Forest Classifier
- Features: HR, BP, SpO₂, Temp, Resp Rate
- Label: Synthetic deterioration (rule-based + noise)
- Explainability: SHAP (optional)

# Testing
make test



# Dependencies
See requirements.txt for full list.

# Contributing
Pull requests welcome! For major changes, please open an issue first to discuss what you’d like to change.

