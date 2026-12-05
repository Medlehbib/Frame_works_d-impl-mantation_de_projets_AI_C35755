
import streamlit as st
import pandas as pd

st.title("Téléchargement de Fichier")

# Télécharger un fichier CSV
fichier = st.file_uploader(
    "Téléchargez un fichier CSV",
    type=["csv"]
)

# Vérifier le fichier
if fichier is not None:

    # Lire le fichier CSV
    data = pd.read_csv(fichier)

    # Afficher les données
    st.write("Aperçu des données :")
    st.write(data)

    st.success("Fichier chargé avec succès !")
