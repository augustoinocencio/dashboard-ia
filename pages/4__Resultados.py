import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="4. Resultados", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 22px 24px; border: 1px solid #1E293B; margin-bottom: 18px; }
.card-red { border-left: 5px solid #EF4444; background: #1C1215; }
.card-green { border-left: 5px solid #22C55E; background: #0F1A14; }
.card-yellow { border-left: 5px solid #EAB308; }
.card-orange { border-left: 5px solid #F97316; }
[data-testid="stMetric"] { background: #151A28; border: 1px solid #1E293B; border-radius: 12px; padding: 16px; }
</style>
""", unsafe_allow_html=True)

st.title("📊 4. Resultados e Discussão")
st.markdown("---")

col1, col2, col3 = st.columns(3)
col1.metric("Estudos Analisados", "5 Trabalhos", "Revisão Bibliográfica")
col2.metric("Eixos Principais", "2 Vertentes", "Substituição & Complementaridade")
col3.metric("Foco Setorial", "Global & Brasil", "Mercado de Trabalho")

st.markdown("---")

st.markdown("""
A análise integrada da literatura evidencia que os impactos da IA Generativa não são homogêneos. Eles combinam efeitos de **substituição** (tarefas estruturadas e repetitivas) e de **complementaridade** (atividades que exigem julgamento humano e pensamento crítico).
""")

st.subheader("📈 Representação Conceitual dos Estudos")

autores_data = pd.DataFrame({
    "Autor": ["Zarifhonarvar (2023)", "Araújo & Rayol (2024)", "Oliveira (2025)", "Hartley et al. (2025)", "Chen et al. (2025)"],
    "Ênfase em Substituição": [3.0, 4.2, 5.5, 7.5, 8.2],
    "Ênfase em Complementaridade": [6.0, 5.2, 5.8, 7.8, 8.6]
})

fig = px.scatter(
    autores_data, x="Ênfase em Substituição", y="Ênfase em Complementaridade",
    text="Autor", range_x=[0, 10], range_y=[0, 10], template="plotly_dark"
)
fig.update_traces(textposition='top center', marker=dict(size=14, color='#A78BFA'))
fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="#E2E8F0")
st.plotly_chart(fig, use_container_width=True)

st.subheader("📋 Matriz SWOT da IA Generativa")

c1, c2 = st.columns(2, gap="medium")

with c1:
    st.markdown("""
    <div class="card card-green">
        <h4>💪 Forças</h4>
        <ul style="color:#CBD5E1;">
            <li>Aumento da produtividade</li>
            <li>Apoio à tomada de decisão</li>
            <li>Automatização de tarefas repetitivas</li>
        </ul>
    </div>
    <div class="card card-yellow">
        <h4>🚀 Oportunidades</h4>
        <ul style="color:#CBD5E1;">
            <li>Desenvolvimento de novas competências</li>
            <li>Transformação digital das organizações</li>
            <li>Novos modelos de trabalho</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="card card-red">
        <h4>⚠️ Fraquezas</h4>
        <ul style="color:#CBD5E1;">
            <li>Dependência tecnológica</li>
            <li>Necessidade de atualização constante</li>
            <li>Limitações em tarefas complexas</li>
        </ul>
    </div>
    <div class="card card-orange">
        <h4>⚡ Ameaças</h4>
        <ul style="color:#CBD5E1;">
            <li>Automação de determinadas ocupações</li>
            <li>Deslocamento de funções</li>
            <li>Ampliação das desigualdades de qualificação</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="card" style="border-left: 5px solid #8B5CF6;">
    <h3>💡 Síntese dos Achados</h3>
    <p style="color:#CBD5E1;">Os resultados demonstram que o futuro do trabalho dependerá menos da competição entre pessoas e inteligência artificial e mais da capacidade de integração e adaptação contínua de competências.</p>
</div>
""", unsafe_allow_html=True)
