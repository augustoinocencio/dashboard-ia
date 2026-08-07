import streamlit as st

st.set_page_config(page_title="1. Introdução", page_icon="📖", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 22px 24px; border: 1px solid #1E293B; margin-bottom: 18px; }
.card-purple { border-left: 5px solid #8B5CF6; }
.card-blue { border-left: 5px solid #3B82F6; }
</style>
""", unsafe_allow_html=True)

st.title("📖 1. Introdução")
st.markdown("---")

st.markdown("""
<div class="card card-blue">
    <h3>Contextualização e Relevância</h3>
    <p style="color:#CBD5E1; line-height:1.7;">
    A evolução das tecnologias digitais tem provocado transformações significativas na organização do trabalho e na estrutura dos mercados profissionais. 
    Entre essas tecnologias, a <strong>Inteligência Artificial Generativa (IA Generativa)</strong> destaca-se pela capacidade de produzir textos, imagens, códigos e análises a partir de grandes volumes de dados.
    <br><br>
    O avanço dessas ferramentas, especialmente após a popularização de sistemas baseados em Grandes Modelos de Linguagem (<em>Large Language Models</em> – LLMs) como o ChatGPT, ampliou o debate sobre os efeitos da inteligência artificial no mercado de trabalho.
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="card card-purple">
        <h3>❓ Questão de Pesquisa</h3>
        <p style="color:#CBD5E1; font-style: italic; line-height:1.6;">
        Em que medida a integração da Inteligência Artificial Generativa no mercado de trabalho atual atua como um fator de substituição ou de complementaridade das competências profissionais?
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card card-purple">
        <h3>🎯 Objetivo do Trabalho</h3>
        <p style="color:#CBD5E1; line-height:1.6;">
        Analisar os impactos da Inteligência Artificial Generativa no mercado de trabalho a partir de uma revisão bibliográfica de estudos que investigam as relações entre automação, produtividade, emprego e transformação das competências profissionais.
        </p>
    </div>
    """, unsafe_allow_html=True)
