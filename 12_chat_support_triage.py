import streamlit as st

st.set_page_config(page_title="Support Triage", layout="centered")

st.title("Customer Support Triage")


def triage(text: str) -> str:
    t = text.lower()
    if any(word in t for word in ["down", "outage", "payment failed", "cannot login"]):
        return "Priority: High. Route to on-call support immediately."
    if any(word in t for word in ["slow", "delay", "error"]):
        return "Priority: Medium. Create a support ticket with logs."
    return "Priority: Normal. Route to product support queue."


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Describe your issue")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    response = triage(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
