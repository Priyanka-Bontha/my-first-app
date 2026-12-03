import streamlit as st

st.title("Hello Priyanka! 👋")
st.write("Naa first Streamlit App!")

name = st.text_input("Nee peru enti?")
if name:
    st.success(f"Hi {name}, welcome!")
