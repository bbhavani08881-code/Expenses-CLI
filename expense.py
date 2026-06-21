import streamlit as st

st.title("Expense Tracker")

amount = st.number_input("Amount", min_value=0.0)

category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills"]
)

description = st.text_input("Description")

if st.button("Add Expense"):
    st.success(
        f"Added ₹{amount} for {category}"
    )