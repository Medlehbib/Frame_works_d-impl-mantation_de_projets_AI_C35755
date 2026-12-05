
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Suivi climatique", page_icon="🌦️")

st.title("🌦️ Tableau de bord climatique")
st.markdown("### Analyse des données climatiques mensuelles")

fichier = st.file_uploader("Importer un fichier CSV", type=["csv"])

if fichier is not None:
    df = pd.read_csv(fichier)

    if "Date" in df.columns and "Temperature" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Temperature"] = pd.to_numeric(
            df["Temperature"], errors="coerce"
        )
        df = df.dropna(subset=["Date", "Temperature"])

        if not df.empty:
            debut = df["Date"].min().date()
            fin = df["Date"].max().date()

            dates = st.date_input(
                "Sélectionner une période",
                value=(debut, fin),
                min_value=debut,
                max_value=fin
            )

            if isinstance(dates, tuple) and len(dates) == 2:
                debut_filtre, fin_filtre = dates
                resultat = df[
                    (df["Date"].dt.date >= debut_filtre) &
                    (df["Date"].dt.date <= fin_filtre)
                ]

                if not resultat.empty:
                    st.subheader("Statistiques descriptives")
                    col1, col2, col3 = st.columns(3)

                    col1.metric("Moyenne", f"{resultat['Temperature'].mean():.2f} °C")
                    col2.metric("Minimum", f"{resultat['Temperature'].min():.2f} °C")
                    col3.metric("Maximum", f"{resultat['Temperature'].max():.2f} °C")

                    st.subheader("Évolution de la température")
                    graphique = resultat.set_index("Date")[["Temperature"]]
                    st.line_chart(graphique)

                    st.subheader("Données filtrées")
                    st.dataframe(resultat)
                else:
                    st.warning("Aucune donnée pour cette période.")
        else:
            st.error("Le fichier ne contient pas de données valides.")
    else:
        st.error("Le CSV doit contenir les colonnes Date et Temperature.")
else:
    st.info("Importez un fichier CSV avec les colonnes Date et Temperature.")
