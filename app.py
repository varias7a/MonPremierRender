import streamlit as st

st.title("Mon premier projet Render")

nom = st.text_input("Votre nom")

if nom:
    st.success(f"Bonjour {nom} !")