#
#Highlights
#- Modular: Each step is isolated and reproducible.
#- Onboarding-friendly: make setup gets new contributors running fast.
#- Streamlit-ready: make dashboard launches the UI instantly.
#- Safe cleanup: make clean removes only generated artifacts.

#

# Makefile for VitalsGuard ER Monitoring Project

# Python environment
PYTHON=python
VENV=.venv
ACTIVATE=. $(VENV)/bin/activate;

# Paths
DATA_RAW=data/raw/sample_vitals.csv
DATA_PROCESSED=data/processed/patient_stream.parquet
MODEL=models/risk_model.pkl
SCALER=models/scaler.pkl

# Default target
.PHONY: help
help:
	@echo "VitalsGuard Makefile Commands:"
	@echo "  make setup         - Create virtual environment and install dependencies"
	@echo "  make simulate      - Generate vitals and label data"
	@echo "  make train         - Train ML model"
	@echo "  make dashboard     - Launch Streamlit dashboard"
	@echo "  make test          - Run unit tests"
	@echo "  make clean         - Remove models and processed data"

# Setup environment
.PHONY: setup
setup:
	$(PYTHON) -m venv $(VENV)
	$(ACTIVATE) pip install -r requirements.txt

# Simulate and label data
.PHONY: simulate
simulate:
	$(ACTIVATE) python src/ingest/stream_simulator.py > $(DATA_RAW)
	$(ACTIVATE) python src/features/simulate_labels.py

# Train model
.PHONY: train
train:
	$(ACTIVATE) python src/models/train_model.py

# Run dashboard
.PHONY: dashboard
dashboard:
	$(ACTIVATE) streamlit run src/dashboard/app.py

# Run tests
.PHONY: test
test:
	$(ACTIVATE) pytest tests/

# Clean artifacts
.PHONY: clean
clean:
	rm -f $(MODEL) $(SCALER)
	rm -f $(DATA_PROCESSED)
