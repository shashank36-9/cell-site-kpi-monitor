import pandas as pd
from .detect_anomalies import detect

def load_and_detect(path):
    return detect(pd.read_csv(path))
