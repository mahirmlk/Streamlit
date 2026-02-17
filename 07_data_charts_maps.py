import pandas as pd
import streamlit as st

st.set_page_config(page_title="Retail Footprint", layout="wide")

st.title("Retail Store Performance and Locations")

stores = pd.DataFrame(
    {
        "Store": ["New York", "Chicago", "Austin", "Seattle", "Miami"],
        "Revenue_k": [920, 730, 610, 540, 500],
        "Customers": [6400, 5200, 4100, 3600, 3400],
        "lat": [40.7128, 41.8781, 30.2672, 47.6062, 25.7617],
        "lon": [-74.0060, -87.6298, -97.7431, -122.3321, -80.1918],
    }
)

st.header("Store Table")
st.dataframe(stores, use_container_width=True)

st.header("Revenue by Store")
st.bar_chart(stores.set_index("Store")["Revenue_k"])

st.header("Store Locations")
st.map(stores[["lat", "lon"]])
