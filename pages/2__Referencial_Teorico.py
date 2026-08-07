import streamlit as st

st.set_page_config(page_title="2. Referencial Teórico", page_icon="🧠", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 22px 24px; border: 1px solid #1E293B; margin-bottom: 18px; }
.card-red { border-left: 5px solid #EF4444; background: #1C1215; }
.card-green { border-left: 5px solid #22C55E; background: #0F1A14; }
.card-blue { border-left: 5px solid #3B82F6; }
</style>
""", unsafe_allow_html=True)

st.title("🧠 2. Referencial Teórico")
st.markdown("---")

st.markdown("O referencial teórico da pesquisa fundamenta-se em três eixos principais que estruturam a discussão sobre a tecnologia e o mercado de trabalho atual:")

tab1, tab2, tab3 = st.tabs(["🤖 IA Generativa e LLMs", "⚖️ Substituição vs. Complementaridade", "🎓 Competências Profissionais"])

with tab1:
    st.markdown("""
    <div class="card card-blue">
        <h3>Inteligência Artificial Generativa e Transformação Tecnológica</h3>
        <ul style="color:#CBD5E1; line-height:1.7;">
            <li>A <strong>Inteligência Artificial (IA)</strong> engloba técnicas computacionais capazes de executar atividades tradicionalmente humanas (aprendizado, reconhecimento de padrões e tomada de decisão).</li>
            <li>O surgimento dos <strong>Grandes Modelos de Linguagem (LLMs)</strong>, como o ChatGPT, representou uma mudança profunda: a tecnologia passou a impactar atividades <strong>predominantemente cognitivas</strong>, e não apenas trabalhos manuais ou repetitivos.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with tab2:
    st.subheader("Mecanismos de Impacto no Trabalho")
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div class="card card-red">
            <h4>🔴 Substituição</h4>
            <p style="color:#CBD5E1;">Ocorre quando sistemas tecnológicos assumem tarefas previsíveis, estruturadas e padronizadas, reduzindo a necessidade de certas funções profissionais.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="card card-green">
            <h4>🟢 Complementaridade</h4>
            <p style="color:#CBD5E1;">Ocorre quando a IA atua como apoio ao trabalhador, ampliando sua produtividade e eficiência. A ocupação não é eliminada, mas a forma de execução é modificada.</p>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("""
    <div class="card card-blue">
        <h3>Competências Profissionais e Adaptação</h3>
        <ul style="color:#CBD5E1; line-height:1.7;">
            <li>Habilidades puramente repetitivas enfrentam maior risco de substituição.</li>
            <li>Competências como <strong>criatividade, pensamento crítico, comunicação e resolução de problemas</strong> ganham relevância central.</li>
            <li>A adaptação depende de estratégias de requalificação (<em>reskilling</em>) e aperfeiçoamento (<em>upskilling</em>), além de condições sociais e institucionais adequadas (especialmente no contexto brasileiro).</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
