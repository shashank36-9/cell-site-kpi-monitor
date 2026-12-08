import streamlit as st
import pandas as pd
from detect_anomalies import detect

st.set_page_config(page_title="Cell Site KPI Monitor", layout="wide")
df=detect(pd.read_csv("data/sample_kpis.csv"))
st.title("Cell Site KPI Monitor")
site=st.sidebar.selectbox("Site", sorted(df.site_id.unique()))
s=df[df.site_id==site].sort_values("timestamp")
c1,c2,c3=st.columns(3)
c1.metric("Alarm rows", int((s.severity>0).sum()))
c2.metric("Min availability", f"{s.availability_pct.min():.2f}%")
c3.metric("Peak latency", f"{s.latency_ms.max():.1f} ms")
st.line_chart(s.set_index("timestamp")[["latency_ms","drop_rate_pct","backhaul_utilization_pct"]])
st.subheader("Detected incidents")
st.dataframe(df[df.severity>0][["timestamp","site_id","alarms","severity"]].sort_values("severity",ascending=False), use_container_width=True)
