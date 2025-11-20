'''
What This Module Does
- Uses clinical-style heuristics to simulate deterioration risk.
- Adds a deterioration column: 1 = deteriorating, 0 = stable.
- Injects a small amount of label noise to mimic real-world uncertainty.
- Saves the labeled dataset for model training.

'''

import pandas as pd
import numpy as np

def label_deterioration(row):
    """Rule-based deterioration logic with optional noise."""
    score = 0

    # Threshold-based scoring
    if row["heart_rate"] > 120 or row["heart_rate"] < 50:
        score += 1
    if row["systolic_bp"] > 160 or row["systolic_bp"] < 90:
        score += 1
    if row["spo2"] < 92:
        score += 1
    if row["temperature"] > 39.0 or row["temperature"] < 35.0:
        score += 1
    if row["resp_rate"] > 25 or row["resp_rate"] < 10:
        score += 1

    # Convert score to label
    label = 1 if score >= 2 else 0

    # Optional noise injection (5% flip)
    if np.random.rand() < 0.05:
        label = 1 - label

    return label

def apply_labels(df: pd.DataFrame) -> pd.DataFrame:
    """Add synthetic deterioration labels to vitals DataFrame."""
    df = df.copy()
    df["deterioration"] = df.apply(label_deterioration, axis=1)
    return df

# Example usage
if __name__ == "__main__":
    df = pd.read_csv("data/raw/sample_vitals.csv")
    labeled_df = apply_labels(df)
    labeled_df.to_parquet("data/processed/patient_stream.parquet", index=False)
    print("Labeled data saved to data/processed/patient_stream.parquet")
