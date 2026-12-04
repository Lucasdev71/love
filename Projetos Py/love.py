import streamlit as st
#criar uma carta

st.set_page_config(
    page_title= "para A",
    page_icon="💌",
    layout = "centered",
    )

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Great+Vibes&display=swap');

.stApp {
    background: #f8eee9;
}

 header, footer {
    visibility: hidden;
}

.block-container {
    max-width: 750px;
    padding-top: 60px;
    padding-bottom: 50px;
}

h1 {
    font-family: 'Great Vibes', cursive !important;
    color: #96566b !important;
    font-size: 65px !important;
    text-align: center;
    font-weight: 400 !important;
}

.intro {
    text-align: center;
    font-family: 'Playfair Display', serif;
    color: #a17c7c;
    font-size: 17px;
    margin-bottom: 45px;
}

.envelope {
    background: #f1d9d2;
    border: 1px solid #e4c3bc;
    border-radius: 8px;
    padding: 55px 20px;
    text-align: center;
    box-shadow: 0 12px 35px rgba(120, 70, 70, 0.10);
}

.heart {
    font-size: 48px;
    margin-bottom: 12px;
}

.envelope-text {
    font-family: 'Playfair Display', serif;
    color: #895968;
    font-size: 21px;
}

.letter {
    background: #fffdf8;
    padding: 45px 40px;
    border: 1px solid #eadfd3;
    border-radius: 4px;
    box-shadow: 0 10px 30px rgba(90, 60, 50, 0.10);
    color: #5f4b47;
    font-family: 'Playfair Display', serif;
    font-size: 17px;
    line-height: 2;
}

.signature {
    font-family: 'Great Vibes', cursive;
    color: #a45f76;
    font-size: 36px;
    text-align: right;
    margin-top: 25px;
}

.stButton > button {
    display: block;
    margin: 25px auto;
    background: #a66b7c;
    color: white;
    border: none;
    border-radius: 30px;
    padding: 12px 35px;
    font-family: 'Playfair Display', serif;
    font-size: 16px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #875064;
    color: white;
    border: none;
    transform: translateY(-2px);
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>Para a Minha Princesa</h1>", unsafe_allow_html=True)

st.markdown("""
<div class="intro">
    Fiz uma pequena surpresa para você.<br>
   ❤️ Espero que goste.❤️
</div>
""", unsafe_allow_html=True)

if "aberta" not in st.session_state:
    st.session_state.aberta = False

if not st.session_state.aberta:
    st.markdown("""
    <div class= "envelope">
    <div class="heart"></div>
    <div class="envelope-text">
    Uma cartinha especial<br>
    Espera por você...

    </div>
    </div>""",unsafe_allow_html=True)         



st.markdown("""
    <style>
    div.stButton {
        display: flex;
        justify-content: center;
        margin-top: -15px;
    }

    div.stButton > button {
        width: auto;
        background-color: #d98b9c;
        color: white;
        border: none;
        border-radius: 20px;
        padding: 6px 20px;
        font-size: 13px;
        transition: 0.3s;
    }

    div.stButton > button:hover {
        background-color: #c87589;
        color: white;
        transform: scale(1.05);
    }
    </style>
    """, unsafe_allow_html=True)

if not st.session_state.aberta:

    co11, co12, co13 = st.columns([1,2,1])

    with co12:
        if st.button("Abrir",use_container_width=True):
            st.session_state.aberta=True
            st.rerun()

else:
    st.markdown("""
<style>
.letter {
    background-color: #fff8f5;
    color: #59434a;
    padding: 35px;
    border-radius: 15px;
    max-width: 600px;
    margin: auto;
}
</style>

<div class="letter">
    <h2>Meu amor,</h2>
    Há um ano, fiz a melhor escolha da minha vida: assumir o compromisso de cuidar, respeitar, dar carinho e, principalmente, amar você.

Depois do dia em que te conheci, nunca mais fui o mesmo. Sempre me vejo mais alegre, mais sorridente. Agradeço por ter você em minha vida, por ter você em todos os momentos, nos dias bons e ruins, e por sempre encontrar em você o meu lugar.

Eu te amo cada dia mais. Como você me falou, não sabemos todas as certezas da vida, mas de uma eu sei e tenho total certeza: **eu sempre escolherei você.**
</div>]
""", unsafe_allow_html=True)

    co11, co12, co13 = st.columns([1,2,1])
    
    with co12:
        if st.button("Fechar",use_container_width=True):
            st.session_state.aberta = False
            st.rerun()

        if st.button("Nosso dia", use_container_width=True):
            st.switch_page("pages/nsh.py")
            st.navigation("projetos","pages"/"nsh.py", "love.py")
            

