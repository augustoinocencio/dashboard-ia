import streamlit as st

st.set_page_config(
    page_title="IA Generativa no Mercado de Trabalho",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== CSS GLOBAL =====
st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 {
    background: linear-gradient(90deg, #60A5FA, #A78BFA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 700 !important;
}
h2, h3 { color: #F1F5F9 !important; font-weight: 600 !important; }
.card {
    background: #151A28;
    border-radius: 12px;
    padding: 22px 24px;
    border: 1px solid #1E293B;
    box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    margin-bottom: 18px;
}
.card-purple { border-left: 5px solid #8B5CF6; }
.card-blue { border-left: 5px solid #3B82F6; }
.card-red { border-left: 5px solid #EF4444; background: #1C1215; }
.card-green { border-left: 5px solid #22C55E; background: #0F1A14; }
.card-yellow { border-left: 5px solid #EAB308; }
.card-orange { border-left: 5px solid #F97316; }
[data-testid="stMetric"] {
    background: #151A28;
    border: 1px solid #1E293B;
    border-radius: 12px;
    padding: 18px 20px;
}
hr { border-color: #1E293B !important; margin: 1.8rem 0 !important; }
</style>
""", unsafe_allow_html=True)

st.title("Inteligência Artificial Generativa no Mercado de Trabalho")
st.subheader("Uma análise sobre substituição e complementaridade das competências profissionais")
st.markdown("---")

col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.markdown("""
    <div class="card card-purple">
        <h3>🎯 Objetivo do Projeto</h3>
        <p style="color:#CBD5E1; line-height:1.7;">
        Este dashboard interativo apresenta os resultados de uma pesquisa bibliográfica qualitativa sobre os impactos da 
        <strong>Inteligência Artificial Generativa</strong> no mercado de trabalho.<br><br>
        A pesquisa investiga se a integração dessas tecnologias atua como um fator de 
        <strong>substituição</strong> ou de <strong>complementaridade</strong> das competências profissionais atuais.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card card-blue">
        <h4 style="margin-top:0;">📄 Informações do Artigo</h4>
        <p style="margin:8px 0; color:#CBD5E1; line-height:1.8;">
        👤 <strong>Autor:</strong> Augusto da Silva Inocencio<br>
        🎓 <strong>Instituição:</strong> UFPB<br>
        📚 <strong>Natureza:</strong> Revisão Bibliográfica<br>
        🔍 <strong>Estudos Analisados:</strong> 5 trabalhos
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.info("👈 Use o menu lateral para navegar entre as seções do trabalho.")
