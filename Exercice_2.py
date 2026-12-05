
import streamlit as st

st.title("Collecte des données utilisateur")

# Entrée de texte
nom = st.text_input("Entrez votre nom :")

# Entrée de nombre
age = st.number_input(
    "Entrez votre âge :",
    min_value=1,
    max_value=120,
    step=1
)

# Sélection du genre
genre = st.selectbox(
    "Choisissez votre genre :",
    ["Masculin", "Féminin", "Autre"]
)

# Bouton de soumission
if st.button("Soumettre"):

    if nom.strip():
        st.write(
            f"Bonjour {nom}, vous avez {age} ans "
            f"et vous êtes {genre}."
        )
    else:
        st.warning("Veuillez entrer votre nom.")
