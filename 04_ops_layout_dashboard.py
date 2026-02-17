import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Ops Dashboard", layout="wide")

st.title("Operations Monitoring Dashboard")

with st.sidebar:
    st.header("Filters")
    region = st.selectbox("Region", ["North", "South", "West", "East"])
    horizon = st.selectbox("Time horizon", ["7 days", "30 days", "90 days"], index=1)

n = {"7 days": 7, "30 days": 30, "90 days": 90}[horizon]
rng = np.random.default_rng(3)
dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=n)
df = pd.DataFrame(
    {
        "date": dates,
        "tickets": rng.integers(80, 180, size=n),
        "uptime": rng.uniform(99.0, 99.99, size=n),
        "response_minutes": rng.normal(35, 8, size=n).clip(10, 70),
    }
)

a, b, c = st.columns(3)
a.metric("Region", region)
b.metric("Avg uptime", f"{df['uptime'].mean():.2f}%")
c.metric("Avg response time", f"{df['response_minutes'].mean():.1f} min")

tab1, tab2 = st.tabs(["Ticket Trend", "Service Quality"])
with tab1:
    st.line_chart(df.set_index("date")["tickets"])
with tab2:
    st.line_chart(df.set_index("date")[["uptime", "response_minutes"]])
