
import streamlit as st
import pandas as pd
import numpy as np

st.title("Dashboard Interactif")

# Génération des données fictives
data = pd.DataFrame(
    np.random.randn(100, 3),
    columns=["Metric 1", "Metric 2", "Metric 3"]
)

# Affichage des données
st.subheader("Données initiales")
st.write(data)

# Filtre des données
min_value = st.slider(
    "Valeur minimale :",
    min_value=float(data["Metric 1"].min()),
    max_value=float(data["Metric 1"].max()),
    value=float(data["Metric 1"].min())
)

# Filtrage
filtered_data = data[
    data["Metric 1"] >= min_value
]

# Affichage du résultat
st.subheader("Données filtrées")
st.write(filtered_data)

# Graphique
st.subheader("Graphique des données filtrées")
st.line_chart(filtered_data)

# Téléchargement des données
csv = filtered_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Télécharger les données filtrées",
    data=csv,
    file_name="donnees_filtrees.csv",
    mime="text/csv"
)
