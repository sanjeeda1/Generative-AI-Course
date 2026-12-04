import streamlit as st

st.title("Price Calculator")
price = st.number_input("Product price", min_value=0.0, value=1000.0)
discount = st.slider("Discount percentage", 0, 50, 10)

if st.button("Calculate"):
    final_price = price - price * discount / 100
    st.success(f"Final Price: {final_price:.2f}")
    st.write(f"Original Price: {price:.2f} | Discount: {discount}%")
    st.table([["Before", "After"], [f"{price:.2f}", f"{final_price:.2f}"]])
