import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales KPI App", layout="wide")

st.title("Sales KPI App")


@st.cache_data(ttl=900)
def load_sales_data() -> pd.DataFrame:
    rng = np.random.default_rng(11)
    dates = pd.date_range("2025-01-01", periods=180, freq="D")
    regions = ["North", "South", "West", "East"]
    df = pd.DataFrame(
        {
            "date": np.repeat(dates, len(regions)),
            "region": regions * len(dates),
            "orders": rng.integers(20, 80, len(dates) * len(regions)),
            "avg_order_value": rng.uniform(45, 130, len(dates) * len(regions)),
        }
    )
    df["revenue"] = df["orders"] * df["avg_order_value"]
    return df


data = load_sales_data()

with st.sidebar:
    st.header("Filters")
    options = sorted(data["region"].unique())
    selected_regions = st.multiselect("Regions", options, default=options)
    min_date = data["date"].min().date()
    max_date = data["date"].max().date()
    start_date, end_date = st.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

filtered = data[
    (data["region"].isin(selected_regions))
    & (data["date"].dt.date >= start_date)
    & (data["date"].dt.date <= end_date)
]
daily = filtered.groupby("date", as_index=False).agg(
    revenue=("revenue", "sum"),
    orders=("orders", "sum"),
)

k1, k2, k3 = st.columns(3)
k1.metric("Revenue", f"${filtered['revenue'].sum():,.0f}")
k2.metric("Orders", f"{int(filtered['orders'].sum()):,}")
k3.metric("Avg order value", f"${filtered['avg_order_value'].mean():.2f}")

st.line_chart(daily.set_index("date")["revenue"])
st.dataframe(filtered.tail(50), use_container_width=True)

export_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data", export_bytes, "sales_filtered.csv", "text/csv")
