import streamlit as st

st.set_page_config(page_title="3. Métodos", page_icon="🔬", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 18px 22px; border: 1px solid #1E293B; margin-bottom: 12px; }
.card-blue { border-left: 4px solid #3B82F6; }
</style>
""", unsafe_allow_html=True)

st.title("🔬 3. Métodos")
st.markdown("---")

st.markdown("""
<div class="card card-blue">
    <h3>Natureza da Pesquisa</h3>
    <p style="color:#CBD5E1;">Este estudo caracteriza-se como uma pesquisa de <strong>natureza qualitativa, exploratória e bibliográfica</strong>. O objetivo central é analisar os impactos da Inteligência Artificial Generativa no mercado de trabalho, focando nos efeitos de substituição e complementaridade.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("📚 Corpus de Análise (Os 5 Estudos)")
st.markdown("A pesquisa estruturou-se a partir da análise crítica de **cinco trabalhos científicos** de referência:")

estudos = [
    ("de Oliveira (2025)", "Analisa o impacto da inteligência artificial e automação no mercado de trabalho brasileiro, destacando desafios de produtividade e qualificação."),
    ("de Araújo & Rayol (2024)", "Discute os impactos nas relações trabalhistas durante a Quarta Revolução Industrial e os desafios regulatórios do desemprego tecnológico."),
    ("Zarifhonarvar (2023)", "Examina a economia do ChatGPT a partir de uma visão de mercado de trabalho, avaliando a exposição de ocupações intelectuais e científicas."),
    ("Hartley et al. (2025)", "Investiga de forma empírica e econômica os efeitos da IA generativa sobre a produtividade e o emprego."),
    ("Chen et al. (2025)", "Discute o dilema entre deslocamento (substituição) e complementaridade no impacto da IA sobre o mercado de trabalho.")
]

for autor, desc in estudos:
    st.markdown(f"""
    <div class="card card-blue">
        <strong style="color:#F1F5F9;">{autor}</strong><br>
        <span style="color:#94A3B8; font-size:14px;">{desc}</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="card card-blue">
    <h3>⚙️ Procedimento de Análise</h3>
    <ol style="color:#CBD5E1;">
        <li><strong>Identificação conceitual:</strong> Mapeamento de termos como automação, substituição, complementaridade e produtividade.</li>
        <li><strong>Comparação de resultados:</strong> Contraste das diferentes interpretações dos autores sobre o impacto nas ocupações.</li>
        <li><strong>Aplicação de Matriz SWOT:</strong> Organização dos fatores internos da tecnologia e externos do mercado de trabalho.</li>
    </ol>
</div>
""", unsafe_allow_html=True)
