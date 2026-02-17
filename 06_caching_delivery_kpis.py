import time

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Delivery KPI Explorer", layout="wide")

st.title("Delivery KPI Explorer")


@st.cache_resource
def get_thresholds() -> dict:
    return {"critical": 0.90, "warning": 0.95}


@st.cache_data(ttl=600)
def load_kpis(days: int) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=days, freq="D")
    return pd.DataFrame(
        {
            "date": dates,
            "orders": rng.integers(800, 1300, size=days),
            "on_time_rate": rng.uniform(0.86, 0.99, size=days),
            "avg_minutes": rng.normal(38, 6, size=days).clip(20, 60),
        }
    )


days = st.slider("Days of data", 30, 365, 90, 10)
start = time.perf_counter()
kpis = load_kpis(days)
elapsed_ms = (time.perf_counter() - start) * 1000

thresholds = get_thresholds()
latest_rate = float(kpis["on_time_rate"].iloc[-1])
status = "Healthy" if latest_rate >= thresholds["warning"] else "Investigate"

st.caption(f"Load time: {elapsed_ms:.2f} ms")
st.metric("Latest on-time rate", f"{latest_rate:.1%}", status)
st.line_chart(kpis.set_index("date")[["on_time_rate", "avg_minutes"]])
st.dataframe(kpis.tail(10), use_container_width=True)
