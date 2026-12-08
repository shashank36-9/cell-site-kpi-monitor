import sys
sys.path.insert(0,"src")
import pandas as pd
from detect_anomalies import detect

def test_congestion_alarm():
    d=pd.DataFrame([{"site_id":"s1","timestamp":"2026-01-01T00:00:00Z","availability_pct":99,"drop_rate_pct":0.1,"latency_ms":20,"backhaul_utilization_pct":95,"power_kw":8}])
    assert "congestion" in detect(d).iloc[0].alarms
