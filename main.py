import os
from dotenv import load_dotenv
from src.llm import criar_modelo
from src.chatbot import mostrar_menu, iniciar_chatbot
# Arquivo 
# Para usar direto no terminal sem o Streamlit
# Carregar variáveis de ambiente
load_dotenv()

# Pegar a chave de API(Configurado para GROQ API)
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print(" Erro: GROQ_API_KEY não encontrada no arquivo .env")
    print("Copie o arquivo .env.example para .env e adicione sua chave de API")
    exit()

# Criando o modelo LLM
llm = criar_modelo(api_key)
print("✓ Modelo carregado com sucesso!\n")

# Mostrando o menu e obtendo o modo
modo_escolhido = mostrar_menu()

# Iniciar o chatbot de terminal 
iniciar_chatbot(llm, modo_escolhido)
