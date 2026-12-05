
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Prévision climatique", page_icon="🌡️")

st.title("🌡️ Prévision des températures")
st.write("Prévision linéaire à partir des données historiques.")

fichier = st.file_uploader("Importer un CSV", type=["csv"])

if fichier is not None:
    df = pd.read_csv(fichier)

    if "Date" in df.columns and "Temperature" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
        df["Temperature"] = pd.to_numeric(
            df["Temperature"], errors="coerce"
        )

        df = df.dropna(subset=["Date", "Temperature"])
        df = df.sort_values("Date").reset_index(drop=True)

        if len(df) >= 2:
            st.subheader("Données historiques")
            st.dataframe(df)

            # Régression linéaire
            x = np.arange(len(df))
            y = df["Temperature"].to_numpy()

            pente, intercept = np.polyfit(x, y, 1)

            # Prévision des six prochaines périodes
            nombre = st.slider(
                "Nombre de périodes à prévoir",
                min_value=1,
                max_value=12,
                value=6
            )

            x_futur = np.arange(len(df), len(df) + nombre)
            y_futur = pente * x_futur + intercept

            # Création des dates futures
            derniere_date = df["Date"].max()
            dates_futures = pd.date_range(
                start=derniere_date,
                periods=nombre + 1,
                freq="MS"
            )[1:]

            historique = pd.DataFrame({
                "Date": df["Date"],
                "Température historique": df["Temperature"],
                "Température prévue": np.nan
            })

            previsions = pd.DataFrame({
                "Date": dates_futures,
                "Température historique": np.nan,
                "Température prévue": y_futur
            })

            graphique = pd.concat(
                [historique, previsions],
                ignore_index=True
            ).set_index("Date")

            st.subheader("Graphique des prévisions")
            st.line_chart(graphique)

            st.subheader("Valeurs prévues")
            st.dataframe(previsions)
        else:
            st.error("Il faut au moins deux observations valides.")
    else:
        st.error("Le fichier doit contenir Date et Temperature.")
else:
    st.info("Importez un fichier CSV pour commencer.")
