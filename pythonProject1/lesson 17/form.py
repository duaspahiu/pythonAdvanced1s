
import streamlit as st

st.set_page_config(
    page_title="My Form",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Personal Information Form")

st.write("Please fill in your personal information below.")

with st.form("my_form", clear_on_submit=True):

    name = st.text_input("Name")

    age = st.slider(
        "Age",
        min_value=0,
        max_value=100,
        value=18
    )

    email = st.text_input("Email")

    biography = st.text_area("Short Bio")

    terms = st.checkbox(
        "I agree to the terms and conditions"
    )

    submit_button = st.form_submit_button(
        label="Submit"
    )

if submit_button:

    if name and email:

        st.success("Form submitted successfully!")

        st.write("### Personal Information")

        st.write("Name of the person is:", name)

        st.write("Age of the person is:", age)

        st.write("Email of the person is:", email)

        st.write("Bio of the person is:", biography)

        if terms:
            st.write("You agreed to the terms and conditions.")
        else:
            st.warning("You did not agree to the terms and conditions.")

    else:
        st.error("Please enter your name and email.")
