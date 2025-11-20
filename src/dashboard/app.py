'''
What This Dashboard Does
- Simulates vitals for multiple patients
- Scores each patient’s deterioration risk using your ML model
- Applies alert logic (e.g., rule + ML hybrid)
- Displays a real-time table with key vitals, risk score, and alert status

- SHAP Integration: Waterfall plot for Patient 1’s risk score.
- Modular Imports: Clean separation of logic across stream_simulator, predict_risk, alert_logic, and explain_shap.
- Live Refresh: 10 iterations of real-time updates with adjustable interval.

'''

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import shap

from src.ingest.stream_simulator import generate_vitals
from src.models.predict_risk import predict_risk
from src.alerts.alert_logic import check_alerts
from src.models.explain_shap import explain_patient

# Streamlit config
st.set_page_config(page_title="VitalsGuard ER Monitor", layout="wide")
st.title("🏥 VitalsGuard: ER Patient Monitoring Dashboard")

# Sidebar controls
num_patients = st.sidebar.slider("Number of Patients", 1, 10, 5)
stream_interval = st.sidebar.slider("Stream Interval (sec)", 1, 10, 2)
simulate = st.sidebar.button("Simulate Stream")

# Main container
placeholder = st.empty()

if simulate:
    patient_ids = [f"PT-{i+1:03d}" for i in range(num_patients)]
    for _ in range(10):  # 10 iterations
        records = [generate_vitals(pid) for pid in patient_ids]
        df = pd.DataFrame(records)

        # Predict risk and apply alerts
        df = predict_risk(df)
        df["alert"] = df.apply(check_alerts, axis=1)

        # Display vitals + risk
        with placeholder.container():
            st.subheader("📊 Live Patient Vitals")
            st.dataframe(df[[
                "timestamp", "patient_id", "heart_rate", "systolic_bp", "spo2",
                "temperature", "risk_score", "risk_level", "alert"
            ]], use_container_width=True)

            # SHAP explainability for first patient
            st.subheader("🔍 Explain Risk Score (Patient 1)")
            with st.expander("View SHAP Explanation"):
                fig, ax = plt.subplots()
                shap_values = explain_patient(df, patient_index=0, plot=False)
                shap.plots.waterfall(shap_values, max_display=6, show=False)
                st.pyplot(fig)

        st.sleep(stream_interval)
