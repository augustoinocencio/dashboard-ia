import streamlit as st

st.set_page_config(page_title="Trabalhos Relacionados", page_icon="📚", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #0B0F19; color: #E2E8F0; }
h1 { background: linear-gradient(90deg, #60A5FA, #A78BFA); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight: 700 !important; }
.card { background: #151A28; border-radius: 12px; padding: 22px 24px; border: 1px solid #1E293B; border-left: 5px solid #8B5CF6; }
</style>
""", unsafe_allow_html=True)

st.title("📚 Trabalhos Relacionados e Autores")
st.markdown("---")

st.markdown("Utilize o filtro abaixo para explorar individualmente o foco de cada estudo analisado:")

trabalhos_dict = {
    "de Oliveira (2025)": "Analisa a automação no mercado brasileiro, apontando que trabalhadores com menor acesso à qualificação enfrentam maiores barreiras de adaptação tecnológica.",
    "de Araújo & Rayol (2024)": "Discutem os reflexos da Quarta Revolução Industrial nas relações de trabalho, enfatizando os riscos de desemprego tecnológico e a urgência de regulação.",
    "Zarifhonarvar (2023)": "Mapeia a economia do ChatGPT, demonstrando que profissões intelectuais, administrativas e científicas sofrem forte alteração devido ao processamento automatizado de dados.",
    "Hartley et al. (2025)": "Evidenciam empiricamente os ganhos de produtividade e a redução do tempo de execução de tarefas promovidos pela IA.",
    "Chen et al. (2025)": "Investigam o dilema entre deslocamento e complementaridade, reforçando o caráter heterogêneo da tecnologia nas funções corporativas."
}

autor = st.selectbox("Selecione um autor:", list(trabalhos_dict.keys()))

st.markdown(f"""
<div class="card">
    <strong style="font-size:18px;">Estudo em destaque: {autor}</strong><br><br>
    <span style="color:#CBD5E1; font-size:16px; line-height:1.6;">{trabalhos_dict[autor]}</span>
</div>
""", unsafe_allow_html=True)
