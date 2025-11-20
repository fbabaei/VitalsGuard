'''
What This Module Does
- Loads labeled vitals data (e.g., with synthetic deterioration labels)
- Trains a RandomForestClassifier with scaling
- Evaluates using classification report and ROC AUC
- Saves both the model and scaler for use in predict_risk.py

'''
import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, roc_auc_score

# Paths
MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)
MODEL_PATH = os.path.join(MODEL_DIR, "risk_model.pkl")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.pkl")

# Features and label
FEATURE_COLS = [
    "heart_rate", "systolic_bp", "diastolic_bp",
    "spo2", "resp_rate", "temperature"
]
LABEL_COL = "deterioration"  # 0 = stable, 1 = deteriorating

def load_data(path="data/processed/patient_stream.parquet") -> pd.DataFrame:
    df = pd.read_parquet(path)
    return df.dropna(subset=FEATURE_COLS + [LABEL_COL])

def train_model(df: pd.DataFrame):
    X = df[FEATURE_COLS]
    y = df[LABEL_COL]

    # Split and scale
    X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Train model
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train_scaled, y_train)

    # Evaluate
    y_pred = clf.predict(X_test_scaled)
    y_prob = clf.predict_proba(X_test_scaled)[:, 1]
    print("Classification Report:\n", classification_report(y_test, y_pred))
    print("ROC AUC Score:", roc_auc_score(y_test, y_prob))

    # Save model and scaler
    joblib.dump(clf, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    print(f"Model saved to {MODEL_PATH}")
    print(f"Scaler saved to {SCALER_PATH}")

if __name__ == "__main__":
    df = load_data()
    train_model(df)
