import streamlit as st

st.set_page_config(page_title="Streamlit Quickstart", layout="centered")

st.title("Streamlit Quickstart")
st.header("Basic Inputs")

name = st.text_input("Your name", "Alex")
role = st.selectbox("Role", ["Analyst", "Manager", "Engineer", "Founder"])
experience = st.slider("Years of experience", 0, 20, 3)

if st.button("Generate intro"):
    st.success(f"{name} works as {role} with {experience} years of experience.")

st.header("Display Elements")
st.write("Use text, metrics, tables, and charts to build UI quickly.")
st.metric("Sample KPI", "98.7%", "+0.6%")
