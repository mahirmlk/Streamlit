import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Simple Multipage Pattern", layout="wide")


def page_home() -> None:
    st.title("Executive Home")
    st.write("Use the sidebar to move between views.")


def page_sales() -> None:
    st.title("Sales View")
    rng = np.random.default_rng(9)
    sales = pd.DataFrame(
        {
            "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "revenue_k": rng.integers(80, 160, 6),
        }
    )
    st.bar_chart(sales.set_index("month"))


def page_operations() -> None:
    st.title("Operations View")
    incidents = pd.DataFrame(
        {
            "priority": ["P1", "P2", "P3"],
            "count": [2, 7, 14],
        }
    )
    st.dataframe(incidents, use_container_width=True)


pages = {
    "Home": page_home,
    "Sales": page_sales,
    "Operations": page_operations,
}

selected = st.sidebar.radio("Go to", list(pages.keys()))
pages[selected]()
