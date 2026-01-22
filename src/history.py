from langchain_core.messages import HumanMessage, SystemMessage

# Controlar o histórico de mensagens
#Cria um novo histórico com a system message
def criar_historico(sistema_prompt: str):
   
    return [SystemMessage(content=sistema_prompt)]

def adicionar_mensagem(historico: list, conteudo: str, tipo: str = "human"):
    """
    Adiciona uma mensagem ao histórico
    tipo: "human" ou "ai"
    """
    if tipo == "human":
        historico.append(HumanMessage(content=conteudo))
    return historico

def limitar_historico(historico: list, limite: int = 10):
    """
    Mantém apenas as últimas N mensagens + a system message
    """
    if len(historico) > limite + 1:
        # Mantém a system message (primeira) + as últimas N mensagens
        historico = [historico[0]] + historico[-(limite):]
    return historico


#Retorna a última mensagem do usuário (HumanMessage)
def obter_ultima_mensagem_usuario(historico: list):
    
    for msg in reversed(historico):
        if isinstance(msg, HumanMessage):
            return msg
    return None

def remover_ultima_mensagem(historico: list):
    
   # Remove a última mensagem do histórico
    
    if historico and isinstance(historico[-1], HumanMessage):
        historico.pop()
    return historico
