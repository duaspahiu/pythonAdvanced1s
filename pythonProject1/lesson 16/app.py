
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Streamlit Interactive App",
    page_icon="💻",
    layout="centered"
)

st.title("💻 Streamlit Interactive Widgets")

st.write("Learn how to use Streamlit components.")

# 1. Button
st.subheader("1. Button")

if st.button("Click Me"):
    st.write("The button has been clicked!")

# 2. Checkbox
st.subheader("2. Checkbox")

if st.checkbox("Check me to show some text"):
    st.write("You're seeing this text because you checked the checkbox!")

# 3. Text Input
st.subheader("3. Text Input")

user_input = st.text_input("Enter some text")

st.write("You entered:", user_input)

# 4. Number Input
st.subheader("4. Number Input")

age = st.number_input(
    "Enter your age",
    min_value=0,
    max_value=100,
    value=18
)

st.write(f"Your age is {age}")

# 5. Text Area
st.subheader("5. Text Area")

message = st.text_area("Enter a message")

st.write("You entered:", message)

# 6. Radio Button
st.subheader("6. Radio Button")

choice = st.radio(
    "Pick one:",
    ["AI", "Python Advanced", "Code 1"]
)

st.write("Your choice is:", choice)

# 7. Success Button
st.subheader("7. Success Message")

if st.button("Success"):
    st.success("Operation was successful!")

# 8. Error Handling
st.subheader("Error Handling")

try:
    result = 1 / 0
    st.write("Result:", result)

except ZeroDivisionError:
    st.error("You cannot divide by zero!")
