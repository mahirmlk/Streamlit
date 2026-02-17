import streamlit as st

st.set_page_config(page_title="Deep Link Filters", layout="centered")

st.title("Deep Linkable City Filter")

cities = ["New York", "Chicago", "Austin", "Seattle", "Miami"]
raw_city = st.query_params.get("city", "New York")
current_city = raw_city[0] if isinstance(raw_city, list) else raw_city
if current_city not in cities:
    current_city = "New York"

selected_city = st.selectbox("City", cities, index=cities.index(current_city))
st.query_params["city"] = selected_city
st.info(f"Shareable URL includes ?city={selected_city}")
