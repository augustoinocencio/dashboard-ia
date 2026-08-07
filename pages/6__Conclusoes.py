import streamlit as st

st.set_page_config(page_title="6. Conclusões", page_icon="✅", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 22px 24px; border: 1px solid #1E293B; margin-bottom: 18px; }
.card-purple { border-left: 5px solid #8B5CF6; }
.card-blue { border-left: 5px solid #3B82F6; }
</style>
""", unsafe_allow_html=True)

st.title("✅ 6. Conclusões e Trabalhos Futuros")
st.markdown("---")

st.markdown("""
<div class="card card-purple">
    <h3>Considerações Finais</h3>
    <p style="color:#CBD5E1; line-height:1.7;">
    A Inteligência Artificial Generativa reconfigura o mercado de trabalho de forma profunda, alterando tarefas e exigindo novas competências. Os resultados demonstram que:
    </p>
    <ul style="color:#CBD5E1;">
        <li>Os impactos <strong>não se resumem à substituição pura</strong> de trabalhadores; há forte potencial de complementaridade e ganho de produtividade.</li>
        <li>Atividades estruturadas e repetitivas concentram maior vulnerabilidade à automação.</li>
        <li>Atividades focadas em julgamento, pensamento crítico e resolução de problemas caminham para a colaboração homem-máquina.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card card-blue">
    <h3>Desafios e Perspectivas</h3>
    <p style="color:#CBD5E1; line-height:1.7;">
    A transição tecnológica bem-sucedida depende de políticas públicas, investimentos em educação continuada (<em>reskilling</em> e <em>upskilling</em>) e estratégias corporativas que combatam a desigualdade de acesso digital, garantindo um desenvolvimento socioeconômico mais inclusivo.
    </p>
</div>
""", unsafe_allow_html=True)
