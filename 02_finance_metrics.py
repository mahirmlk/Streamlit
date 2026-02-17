import pandas as pd
import streamlit as st

st.set_page_config(page_title="Finance Snapshot", layout="wide")

st.title("Personal Finance Snapshot")
st.header("Monthly Budget Inputs")

income = st.number_input("Monthly income", min_value=0, value=6000, step=100)
rent = st.number_input("Rent", min_value=0, value=1800, step=50)
food = st.number_input("Food", min_value=0, value=700, step=25)
transport = st.number_input("Transport", min_value=0, value=350, step=25)
other = st.number_input("Other expenses", min_value=0, value=500, step=25)

expenses = rent + food + transport + other
savings = income - expenses
savings_rate = 0 if income == 0 else savings / income

c1, c2, c3 = st.columns(3)
c1.metric("Total expenses", f"${expenses:,.0f}")
c2.metric("Monthly savings", f"${savings:,.0f}", delta=f"{savings_rate:.1%}")
c3.metric("Savings target", "20%", delta=f"{savings_rate - 0.20:+.1%}")

st.header("Expense Breakdown")
breakdown = pd.DataFrame(
    {
        "Category": ["Rent", "Food", "Transport", "Other"],
        "Amount": [rent, food, transport, other],
    }
)
st.bar_chart(breakdown.set_index("Category"))
