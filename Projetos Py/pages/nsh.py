
import streamlit as st
from datetime import datetime as dt

st.title("Há quanto tempo escolho você")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700&family=Great+Vibes&display=swap');

.stApp {
    background: linear-gradient(135deg, #fff5f5, #fce8ec);
    color: #684b50;
}
header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 850px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

h1 {
    font-family: 'Great Vibes', cursive !important;
    color: #bd7185 !important;
    font-size: 4rem !important;
    text-align: center;
}   

.historia-intro {
    font-family: 'Playfair Display', serif;
    color: #87666d;
    text-align: center;
    font-size: 1.15rem;
    margin: 15px 0 40px 0;
}

.contador {
    box-shadow: 0 8px 25px rgba(160, 100, 120, 0.10);
}

.stMetric {
    background: #fff8fa;
    border: 1px solid #f3dce2;
    padding: 15px 8px;
    border-radius: 15px;
    text-align: center;
}

.stMetric label {
    color: #a66c7c !important;
    font-family: 'Playfair Display', serif;
}

.stMetric [data-testid="stMetricValue"] {
    color: #bd7185;
    font-family: 'Playfair Display', serif;
}

.stButton > button {
    background-color: #bd7185 !important;
    color: white !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 8px 25px !important;
    width: auto !important;
    font-family: 'Playfair Display', serif !important;
    font-size: 15px !important;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background-color: #a85e73 !important;
    color: white !important;
    transform: scale(1.03);
}

#MainMenu, footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="historia-intro">Cada segundo ao seu lado faz parte da nossa história</div>',
    unsafe_allow_html=True
)

alvo = dt(2025, 12, 13, 21, 21, 0)

@st.fragment(run_every=1)
def atualizar_contagem():
    agora = dt.now()
    soma = agora - alvo

    dias = soma.days
    horas, resto = divmod(soma.seconds, 3600)
    minutos, segundos = divmod(resto, 60)

    st.markdown('<div class="contador">', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Dias", f"{dias:02d}")
    c2.metric("Horas", f"{horas:02d}")
    c3.metric("Minutos", f"{minutos:02d}")
    c4.metric("Segundos", f"{segundos:02d}")

    st.markdown('</div>', unsafe_allow_html=True)

atualizar_contagem()

st.markdown("""
<div style="
    text-align:center;
    margin-top:35px;
    font-family:'Great Vibes', cursive;
    color:#bd7185;
    font-size:2rem;">
    que venham muitos anos ao seu lado... ❤️
</div>
""", unsafe_allow_html=True)

co11, co12, co13 = st.columns([1,0.27,1])
with co12:
    if st.button("voltar", use_container_width=True):
            st.switch_page("love.py")
            st.navigation("projetos","pages"/"nsh.py", "love.py")

