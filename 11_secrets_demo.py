import os

import streamlit as st

st.set_page_config(page_title="Secrets Demo", layout="centered")

st.title("Secrets and Environment Demo")

api_key = ""
if "OPENAI_API_KEY" in st.secrets:
    api_key = st.secrets["OPENAI_API_KEY"]
else:
    api_key = os.getenv("OPENAI_API_KEY", "")

if api_key:
    masked = f"{api_key[:4]}...{api_key[-4:]}" if len(api_key) > 8 else "Set"
    st.success(f"API key is configured: {masked}")
else:
    st.warning("No API key found. Add OPENAI_API_KEY in secrets or environment.")
