import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Bolisetty Jayani Calculator",
    page_icon="🧮",
    layout="centered"
)

# Title
st.title("🧮 Bolisetty Jayani Calculator")
st.write("Perform basic arithmetic operations.")

# Input Numbers
num1 = st.number_input("Enter First Number", value=0.0)
num2 = st.number_input("Enter Second Number", value=0.0)

# Operation Selection
operation = st.selectbox(
    "Choose Operation",
    ("Addition", "Subtraction", "Multiplication", "Division")
)

# Calculate Button
if st.button("Calculate"):
    if operation == "Addition":
        result = num1 + num2
        symbol = "+"

    elif operation == "Subtraction":
        result = num1 - num2
        symbol = "-"

    elif operation == "Multiplication":
        result = num1 * num2
        symbol = "×"

    elif operation == "Division":
        if num2 == 0:
            st.error("Division by zero is not allowed!")
            st.stop()
        result = num1 / num2
        symbol = "÷"

    st.success(f"Result: {num1} {symbol} {num2} = {result}")

# Footer
st.markdown("---")
st.markdown(
    "<center><b>Developed by Bolisetty Jayani</b></center>",
    unsafe_allow_html=True
)