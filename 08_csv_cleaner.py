import pandas as pd
import streamlit as st

st.set_page_config(page_title="CSV Cleaner", layout="centered")

st.title("CSV Cleaner and Exporter")

uploaded = st.file_uploader("Upload CSV", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
    st.header("Raw Data")
    st.dataframe(df.head(20), use_container_width=True)

    cleaned = df.drop_duplicates().copy()
    for col in cleaned.select_dtypes(include="object").columns:
        cleaned[col] = cleaned[col].astype(str).str.strip()

    st.header("Cleaned Data")
    st.dataframe(cleaned.head(20), use_container_width=True)

    csv_bytes = cleaned.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download cleaned CSV",
        data=csv_bytes,
        file_name="cleaned_data.csv",
        mime="text/csv",
    )
