import streamlit as st

st.title("Sriraj's First Web App")

name = st.text_input("Enter Your Name")

if name:
    st.write("Hello", name)