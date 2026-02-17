import streamlit as st

st.set_page_config(page_title="Snack Store Cart", layout="centered")

st.title("Snack Store Cart")

catalog = {
    "Coffee Beans": 14.0,
    "Green Tea": 9.0,
    "Dark Chocolate": 6.5,
    "Protein Bar": 3.0,
}

if "cart" not in st.session_state:
    st.session_state.cart = {}


def add_item(item: str) -> None:
    st.session_state.cart[item] = st.session_state.cart.get(item, 0) + 1


def remove_item(item: str) -> None:
    if item in st.session_state.cart:
        st.session_state.cart[item] -= 1
        if st.session_state.cart[item] <= 0:
            del st.session_state.cart[item]


st.header("Catalog")
for item, price in catalog.items():
    c1, c2, c3 = st.columns([3, 1, 1])
    c1.write(f"{item} - ${price:.2f}")
    c2.button("+", key=f"add_{item}", on_click=add_item, args=(item,))
    c3.button("-", key=f"remove_{item}", on_click=remove_item, args=(item,))

subtotal = sum(catalog[item] * qty for item, qty in st.session_state.cart.items())

st.header("Cart Summary")
st.write(st.session_state.cart if st.session_state.cart else "Cart is empty")
st.metric("Subtotal", f"${subtotal:.2f}")
