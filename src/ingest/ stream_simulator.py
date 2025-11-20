'''
Usage Tips
- Streaming to dashboard: Replace print() with a Kafka/Redis/Socket emit or write to a shared file.
- Batch mode: Set iterations=1 and save to data/raw/sample_vitals.csv for training/testing.
- Patient ID reuse: Keeps patient identity consistent across time slices.

'''
import random
import time
import uuid
import pandas as pd
from datetime import datetime

# Define ranges for simulated vitals
VITAL_RANGES = {
    "heart_rate": (60, 130),         # bpm
    "systolic_bp": (90, 180),        # mmHg
    "diastolic_bp": (60, 110),       # mmHg
    "spo2": (85, 100),               # %
    "resp_rate": (12, 30),           # breaths/min
    "temperature": (35.5, 40.0),     # °C
}

def generate_vitals(patient_id: str) -> dict:
    """Generate a single vitals record for a patient."""
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "patient_id": patient_id,
        "heart_rate": random.randint(*VITAL_RANGES["heart_rate"]),
        "systolic_bp": random.randint(*VITAL_RANGES["systolic_bp"]),
        "diastolic_bp": random.randint(*VITAL_RANGES["diastolic_bp"]),
        "spo2": random.randint(*VITAL_RANGES["spo2"]),
        "resp_rate": random.randint(*VITAL_RANGES["resp_rate"]),
        "temperature": round(random.uniform(*VITAL_RANGES["temperature"]), 1),
    }

def stream_vitals(num_patients=5, interval_sec=2, iterations=10):
    """Simulate a stream of vitals for multiple patients."""
    patient_ids = [str(uuid.uuid4())[:8] for _ in range(num_patients)]
    for _ in range(iterations):
        records = [generate_vitals(pid) for pid in patient_ids]
        df = pd.DataFrame(records)
        print(df.to_json(orient="records", lines=True))  # or yield df
        time.sleep(interval_sec)

if __name__ == "__main__":
    stream_vitals()
