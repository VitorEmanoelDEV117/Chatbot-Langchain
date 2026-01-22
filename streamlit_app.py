import streamlit as st
import os
from dotenv import load_dotenv
from src.llm import criar_modelo
from src.history import criar_historico, adicionar_mensagem, limitar_historico, remover_ultima_mensagem
from src.chatbot import MODOS
# Emojis usados para melhorar a interface do Streamlit não afetará o funcionamento
# Por pragmatismo use main.py para rodar no terminal e streamlit_app.py para rodar com Streamlit
# Carregar variáveis de ambiente
load_dotenv()

# Configurar página do Streamlit
st.set_page_config(
    page_title="Chatbot com IA",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
    <style>
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        gap: 1rem;
    }
    .chat-message.user {
        background-color: #e3f2fd;
    }
    .chat-message.bot {
        background-color: #f3e5f5;
    }
    </style>
""", unsafe_allow_html=True)

# Converter MODOS para o formato que Streamlit precisa (nome + descricao -> sistema prompt)
modos_streamlit = {f"{modo['nome']} - {modo['descricao']}": modo['sistema'] for modo in MODOS.values()}

# Inicializar o estado da sessão
if "historico" not in st.session_state:
    st.session_state.historico = []

if "modo" not in st.session_state:
    st.session_state.modo = "Assistente - Assistente geral e amigável"

if "llm" not in st.session_state:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error(" Erro: GROQ_API_KEY não encontrada no arquivo .env")
        st.info("1. Copie .env.example para .env\n2. Adicione sua chave de API do Groq")
        st.stop()

    try:
        st.session_state.llm = criar_modelo(api_key)
    except Exception as e:
        st.error(f" Erro ao conectar na API: {e}")
        st.stop()

# Header
st.title("🤖 Chatbot com IA")
st.caption("Powered by Groq + LangChain")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configurações")

    novo_modo = st.selectbox(
        "Escolha um modo de conversa:",
        list(modos_streamlit.keys()),
        index=list(modos_streamlit.keys()).index(st.session_state.modo)
    )

    # Se mudou o modo, limpar histórico
    if novo_modo != st.session_state.modo:
        st.session_state.modo = novo_modo
        st.session_state.historico = []
        st.rerun()

    st.info(f"📌 Modo atual: **{st.session_state.modo}**")

    # Botão para limpar conversa
    if st.button("🗑️ Limpar conversa", use_container_width=True):
        st.session_state.historico = []
        st.success("✓ Conversa limpa!")
        st.rerun()

# Exibir histórico
if st.session_state.historico:
    st.subheader("💬 Histórico")
    for msg in st.session_state.historico:
        if hasattr(msg, 'type') and msg.type == 'human':
            with st.chat_message("user"):
                st.write(msg.content)
        elif hasattr(msg, 'type') and msg.type == 'ai':
            with st.chat_message("assistant"):
                st.write(msg.content)
else:
    st.info("Nenhuma conversa iniciada ainda. Digite uma mensagem para começar!")

# Campo de entrada
st.subheader("📝 Nova mensagem")

col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_input(
        "Digite sua mensagem:",
        placeholder="Escreva algo aqui...",
        label_visibility="collapsed"
    )

with col2:
    enviar_button = st.button("Enviar", use_container_width=True)

# Processar mensagem
if enviar_button and user_input:
    if not st.session_state.historico:
        # Criar histórico com o sistema prompt do modo
        st.session_state.historico = criar_historico(modos_streamlit[st.session_state.modo])

    try:
        # Adicionar mensagem do usuário
        st.session_state.historico = adicionar_mensagem(
            st.session_state.historico,
            user_input,
            tipo="human"
        )

        # Mostrar mensagem do usuário
        with st.chat_message("user"):
            st.write(user_input)

        # Gerar resposta
        with st.spinner("🤔 Pensando..."):
            response = st.session_state.llm.invoke(st.session_state.historico)

        # Adicionar resposta ao histórico
        st.session_state.historico.append(response)

        # Limitar histórico
        st.session_state.historico = limitar_historico(st.session_state.historico, limite=10)

        # Mostrar resposta
        with st.chat_message("assistant"):
            st.write(response.content)

        # Limpar input
        st.rerun()

    except Exception as e:
        st.error(" Desculpa, não consegui processar sua mensagem neste momento.")
        st.error("A API pode estar indisponível. Tente novamente em alguns segundos.")
        # Remover a última mensagem do histórico
        st.session_state.historico = remover_ultima_mensagem(st.session_state.historico)

# Footer
st.divider()
st.caption("💡 Dica: Mude o modo de conversa na lateral para explorar diferentes capacidades da IA!")
