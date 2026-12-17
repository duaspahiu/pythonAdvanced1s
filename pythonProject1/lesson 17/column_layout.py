
import streamlit as st

st.set_page_config(
    page_title="Column Layout",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Streamlit Column Layout")

st.write("Ky projekt demonstron përdorimin e 5 kolonave në Streamlit.")

st.subheader("My Five Columns")

col1, col2, col3, col4, col5 = st.columns(
    5,
    gap="small",
    vertical_alignment="center"
)

with col1:
    st.header("Kolona e parë")
    st.write("Kjo është kolona e parë.")
    st.metric("Books", 100)

with col2:
    st.header("Kolona e dytë")
    st.write("Kjo është kolona e dytë.")
    st.metric("Students", 50)

with col3:
    st.header("Kolona e tretë")
    st.write("Kjo është kolona e tretë.")
    st.metric("Projects", 25)

with col4:
    st.header("Kolona e katërt")
    st.write("Kjo është kolona e katërt.")
    st.metric("Courses", 15)

with col5:
    st.header("Kolona e pestë")
    st.write("Kjo është kolona e pestë.")
    st.metric("Tasks", 10)

st.success("All five columns are working!")

st.subheader("Thank you for visiting!")
