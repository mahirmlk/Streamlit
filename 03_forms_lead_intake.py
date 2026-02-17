import streamlit as st

st.set_page_config(page_title="Lead Intake", layout="centered")

st.title("B2B Lead Intake")
st.header("Lead Form")

with st.form("lead_form", clear_on_submit=True):
    company = st.text_input("Company")
    contact = st.text_input("Contact person")
    email = st.text_input("Email")
    team_size = st.selectbox("Company size", ["1-10", "11-50", "51-200", "201+"])
    pain_point = st.text_area("Primary pain point")
    budget = st.slider("Estimated monthly budget (USD)", 500, 50000, 5000, 500)
    submitted = st.form_submit_button("Submit lead")

if submitted:
    valid = company.strip() and contact.strip() and ("@" in email and "." in email)
    if not valid:
        st.error("Enter company, contact, and a valid email.")
    else:
        st.success("Lead captured.")
        st.json(
            {
                "company": company,
                "contact": contact,
                "email": email,
                "team_size": team_size,
                "pain_point": pain_point,
                "budget": budget,
            }
        )
