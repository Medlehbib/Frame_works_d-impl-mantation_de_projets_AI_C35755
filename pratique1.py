
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard personnalisé",
    page_icon="🚀",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #eef3f8;
}
h1 {
    color: #154360;
}
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("🚀 Dashboard personnalisé")
st.markdown("### Bienvenue dans votre espace d'analyse")

st.divider()

st.subheader("📊 Indicateurs principaux")

col1, col2, col3 = st.columns(3)

col1.metric("Ventes", "15 000", "+12 %")
col2.metric("Clients", "250", "+8 %")
col3.metric("Produits", "75", "+5 %")

st.divider()

st.subheader("📈 Évolution des ventes")

df = pd.DataFrame({
    "Mois": ["Janvier", "Février", "Mars", "Avril", "Mai"],
    "Ventes": [100, 150, 130, 190, 220]
})

st.line_chart(df.set_index("Mois"))

st.markdown("### 💡 Conclusion")
st.success("Les ventes présentent une évolution positive.")
