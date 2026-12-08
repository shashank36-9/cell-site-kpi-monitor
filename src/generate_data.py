import numpy as np
import pandas as pd
from pathlib import Path

def generate(path="data/sample_kpis.csv", seed=7):
    rng=np.random.default_rng(seed)
    ts=pd.date_range("2026-01-01", periods=24*30, freq="h", tz="UTC")
    rows=[]
    for i in range(10):
        site=f"site-{i+1:02d}"
        for t in ts:
            hour=t.hour
            traffic=45+25*np.sin((hour-8)*np.pi/12)+rng.normal(0,4)
            row={"site_id":site,"timestamp":t,"region":f"R{i%3+1}",
                 "availability_pct":99.7+rng.normal(0,.15),
                 "downlink_mbps":max(1,traffic),"uplink_mbps":max(1,traffic*.25),
                 "latency_ms":35+rng.normal(0,5),"drop_rate_pct":.5+abs(rng.normal(0,.25)),
                 "connected_users":int(max(10,traffic*8+rng.normal(0,15))),
                 "power_kw":8+rng.normal(0,.4),"backhaul_utilization_pct":55+traffic*.45+rng.normal(0,3)}
            rows.append(row)
    df=pd.DataFrame(rows)
    # Known incidents for validation: power, congestion, and latency.
    df.loc[(df.site_id=="site-03") & (df.timestamp.between("2026-01-10", "2026-01-10 03:00", inclusive="both")), "power_kw"]*=.35
    df.loc[(df.site_id=="site-06") & (df.timestamp.between("2026-01-15", "2026-01-15 04:00", inclusive="both")), "backhaul_utilization_pct"]=96
    df.loc[(df.site_id=="site-09") & (df.timestamp.between("2026-01-20", "2026-01-20 02:00", inclusive="both")), "latency_ms"]=150
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path,index=False)
    return df

if __name__=="__main__": generate()
