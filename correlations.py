
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Analyse des corrélations", page_icon="📉")

st.title("📉 Analyse des corrélations")
st.write("Étude de la relation entre deux variables numériques.")

fichier = st.file_uploader("Importer un fichier CSV", type=["csv"])

if fichier is not None:
    df = pd.read_csv(fichier)

    colonnes_numeriques = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(colonnes_numeriques) >= 2:
        col1, col2 = st.columns(2)

        with col1:
            variable_x = st.selectbox(
                "Choisir la variable X",
                colonnes_numeriques,
                index=0
            )

        with col2:
            variable_y = st.selectbox(
                "Choisir la variable Y",
                colonnes_numeriques,
                index=1
            )

        donnees = df[[variable_x, variable_y]].dropna()

        if variable_x != variable_y and len(donnees) >= 2:
            correlation = donnees[variable_x].corr(
                donnees[variable_y]
            )

            st.subheader("Nuage de points")

            st.scatter_chart(
                donnees,
                x=variable_x,
                y=variable_y
            )

            st.metric(
                "Coefficient de corrélation",
                f"{correlation:.3f}"
            )

            if correlation > 0:
                st.success("Corrélation positive.")
            elif correlation < 0:
                st.info("Corrélation négative.")
            else:
                st.warning("Corrélation nulle ou très faible.")
        else:
            st.warning(
                "Choisissez deux variables différentes "
                "avec au moins deux lignes valides."
            )
    else:
        st.error("Le fichier doit contenir au moins deux colonnes numériques.")
else:
    st.info("Importez un fichier CSV pour commencer.")
