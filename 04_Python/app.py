import streamlit as st
from main import responder

st.set_page_config(
    page_title="IA Analytics",
    page_icon="🤖",
    layout="wide"
)

# ==========================
# Memória da conversa
# ==========================

if "chat" not in st.session_state:
    st.session_state.chat = []

# ==========================
# Sidebar
# ==========================

with st.sidebar:

    st.title("🤖 IA Analytics")

    ## st.title("APP - TESTE 17/07 18:47")

    st.caption("Transformando dados em decisões inteligentes")

    st.markdown("---")

    if st.button("🧹 Nova conversa"):
        st.session_state.chat = []
        st.rerun()

    st.markdown("---")

    st.caption("Versão 2.0")

# ==========================
# Cabeçalho
# ==========================

st.title("🤖 IA Analytics")

st.write(
    "Faça perguntas em linguagem natural sobre os indicadores do Data Warehouse."
)


# ==========================
# Histórico
# ==========================

def formatar_html(texto):
    # Divide em parágrafos usando \n\n
    paragrafos = texto.split("\n\n")
    # Envolve cada bloco em <p>
    return "".join([f"<p>{p}</p>" for p in paragrafos])

for mensagem in st.session_state.chat:
    with st.chat_message(mensagem["role"]):
        st.write(formatar_html(mensagem["content"]), unsafe_allow_html=True)


#for mensagem in st.session_state.chat:

    #with st.chat_message(mensagem["role"]):
        #st.write(mensagem["content"], unsafe_allow_html=True)

# ==========================
# Entrada do usuário
# ==========================

pergunta = st.chat_input("Digite sua pergunta...")

if pergunta:

    st.session_state.chat.append(
        {
            "role": "user",
            "content": pergunta
        }
    )

    with st.spinner("🤖 Analisando..."):
        
        resposta = responder(pergunta)
        
    st.session_state.chat.append(
        {
            "role": "assistant",
            "content": resposta
        }
    )

    st.rerun()