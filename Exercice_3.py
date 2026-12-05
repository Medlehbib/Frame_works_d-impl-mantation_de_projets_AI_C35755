
import streamlit as st
import pandas as pd
import numpy as np

st.title("Visualisation de Données")

# Données fictives
data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["A", "B", "C"]
)

# Graphique linéaire
st.subheader("Graphique linéaire")
st.line_chart(data)

# Graphique à barres
st.subheader("Graphique à barres")
st.bar_chart(data)

# Coordonnées géographiques
coordinates = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50]
    + [48.8566, 2.3522],
    columns=["lat", "lon"]
)

# Carte géographique
st.subheader("Carte géographique")
st.map(coordinates)
