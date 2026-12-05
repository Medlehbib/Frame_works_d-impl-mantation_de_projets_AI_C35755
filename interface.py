
import streamlit as st

st.set_page_config(
    page_title="Mon Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f3f6fa;
}
h1 {
    color: #17365d;
}
h2, h3 {
    color: #2471a3;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 Mon tableau de bord")
st.markdown("Bienvenue dans mon application interactive.")

st.divider()

st.header("📈 Section 1 : Présentation")
st.write("Cette section présente les objectifs du tableau de bord.")

st.header("📋 Section 2 : Informations")
col1, col2, col3 = st.columns(3)

col1.metric("Utilisateurs", 120)
col2.metric("Visites", 350)
col3.metric("Progression", "85 %")

st.header("📝 Section 3 : Commentaires")
st.info("Les données présentées sont des exemples fictifs.")

st.markdown("**Application réalisée avec Python et Streamlit.**")
