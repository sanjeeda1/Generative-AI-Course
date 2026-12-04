import streamlit as st

st.title("Simple Sales Dashboard")
st.write("Select a month to view sales and compare monthly sales.")
months = ["January", "February", "March", "April"]
sales = {"January": 1200, "February": 1500, "March": 900, "April": 2000}
month = st.selectbox("Select month", months)
st.metric(f"{month} Sales", sales[month])
st.write("Chart order: January, February, March, April")
st.bar_chart(list(sales.values()))
