from langchain_groq import ChatGroq

# Configurar o modelo da API Groq
# Cria e retorna uma instância do modelo Groq
# Cuidado ao usar o Mixtral pois foi descontinuado pela Groq
def criar_modelo(api_key: str):
    
    try:
        llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=api_key,
            temperature=0.7
        )
        return llm
    except Exception as e:
        print(f" Erro ao conectar na API: {e}")
        print("Verifique sua chave de API ou conexão com internet.")
        exit()
