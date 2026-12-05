
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Comparaison agricole", page_icon="🌱")

st.title("🌱 Comparaison des cultures agricoles")
st.markdown("Analyse et comparaison des rendements agricoles.")

fichier = st.file_uploader("Importer les données agricoles", type=["csv"])

if fichier is not None:
    df = pd.read_csv(fichier)

    colonnes = ["Culture", "Rendement"]
    if all(col in df.columns for col in colonnes):
        df["Rendement"] = pd.to_numeric(df["Rendement"], errors="coerce")
        df = df.dropna(subset=["Culture", "Rendement"])

        cultures = st.multiselect(
            "Sélectionner les cultures :",
            options=df["Culture"].unique().tolist(),
            default=df["Culture"].unique().tolist()
        )

        resultat = df[df["Culture"].isin(cultures)]

        st.subheader("Tableau des cultures")
        st.dataframe(resultat)

        if not resultat.empty:
            comparaison = (
                resultat.groupby("Culture")["Rendement"]
                .mean()
                .sort_values(ascending=False)
            )

            st.subheader("Comparaison des rendements")
            st.bar_chart(comparaison)

            meilleure = comparaison.idxmax()
            st.success(
                f"La culture avec le meilleur rendement moyen est : {meilleure}"
            )
        else:
            st.warning("Sélectionnez au moins une culture.")
    else:
        st.error("Le fichier doit contenir Culture et Rendement.")
else:
    st.info("Importez un fichier CSV pour commencer.")
