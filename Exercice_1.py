
import streamlit as st

# Titre de l'application
st.title("Bienvenue dans Streamlit!")

# Texte simple
st.text(
    "Streamlit permet de créer des dashboards "
    "interactifs rapidement."
)

# Bouton interactif
if st.button("Cliquez-moi"):
    st.success("Vous avez cliqué sur le bouton!")
