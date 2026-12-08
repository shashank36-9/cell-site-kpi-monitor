# Cell Site KPI Monitor and Outage Anomaly Detector

**Status: starter MVP — extend and test before claiming completion.**

A transparent Python/Streamlit prototype for monitoring cell-site KPIs and ranking abnormal rows. It uses generated data only; it is not connected to a telecom network.

## Run

```bash
pip install -r requirements.txt
python src/generate_data.py
streamlit run src/dashboard.py
pytest
```

## What to add

Add SQLite ingestion, missing-data handling, rolling z-scores, screenshots, incident-detection metrics, and an architecture diagram. Explain every threshold in the final README.
