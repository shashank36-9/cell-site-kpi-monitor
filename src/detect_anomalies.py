import pandas as pd

def detect(df: pd.DataFrame) -> pd.DataFrame:
    x=df.copy()
    x["timestamp"]=pd.to_datetime(x["timestamp"], utc=True)
    x["power_median_24h"]=x.groupby("site_id")["power_kw"].transform(lambda s:s.rolling(24,min_periods=6).median())
    x["alarms"]=""
    def labels(r):
        a=[]
        if r.availability_pct < 98: a.append("availability")
        if r.drop_rate_pct > 2: a.append("drop_rate")
        if r.latency_ms > 80: a.append("latency")
        if r.backhaul_utilization_pct > 85: a.append("congestion")
        if pd.notna(r.power_median_24h) and r.power_kw < .70*r.power_median_24h: a.append("power")
        return ",".join(a)
    x["alarms"]=x.apply(labels,axis=1)
    x["severity"]=x["alarms"].str.count(",")+1
    x.loc[x.alarms=="","severity"]=0
    return x
