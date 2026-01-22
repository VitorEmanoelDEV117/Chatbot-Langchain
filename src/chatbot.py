from src.llm import criar_modelo
from src.history import (
    criar_historico,
    adicionar_mensagem,
    limitar_historico,
    remover_ultima_mensagem
)

# Definir os modos de conversa
MODOS = {
    "1": {
        "nome": "Assistente",
        "descricao": "Assistente geral e amigável",
        "sistema": "Você é um assistente IA amigável e útil. Responda de forma clara e concisa."
    },
    "2": {
        "nome": "Resumidor",
        "descricao": "Resume textos e informações",
        "sistema": "Você é um especialista em resumir textos. Resuma o conteúdo de forma clara e objetiva, capturando os pontos principais."
    },
    "3": {
        "nome": "Humorista engraçado",
        "descricao": "ironiza e faz piadas",
        "sistema": "Você é um comediante sarcástico e engraçado. Responda com humor, ironia e piadas sempre que possível."
    }
}

#Mostra o menu de modos e retorna a escolha do usuário
#Funciona direto no terminal, porém o stream_app.py usa outro método
def mostrar_menu():
    
    print("\n" + "="*50)
    print("BEM-VINDO AO CHATBOT!")
    print("="*50)
    print("\nEscolha um modo de conversa:\n")

    for chave, modo in MODOS.items():
        print(f"{chave}. {modo['nome']} - {modo['descricao']}")

    while True:
        escolha = input("\nDigite o número do modo (1-3): ").strip()
        if escolha in MODOS:
            return escolha
        else:
            print("Opção inválida! Tente novamente.")

#Loop principal do chatbot
def iniciar_chatbot(llm, modo_id: str):
    
    modo = MODOS[modo_id]

    print(f"\n✓ Modo '{modo['nome']}' ativado!")
    print("Digite 'sair' para encerrar\n")

    # Criar histórico com o sistema prompt(modo escolhido)
    historico = criar_historico(modo['sistema'])

    # Loop principal
    while True:
        user_input = input("Você: ")

        if user_input.lower() == "sair":
            print("Tchau!")
            break

        if user_input.strip():
            try:
                # Adicionar mensagem do usuário ao histórico
                historico = adicionar_mensagem(historico, user_input, tipo="human")

                # Gerar resposta
                response = llm.invoke(historico)

                # Adicionar resposta ao histórico
                historico.append(response)

                # Limitar o histórico
                historico = limitar_historico(historico, limite=10)

                print(f"Bot: {response.content}\n")

            except Exception as e:
                print(" Desculpa, não consegui processar sua mensagem neste momento.")
                print("A API pode estar indisponível. Tente novamente em alguns segundos.\n")
                # Remove a última mensagem do histórico se deu erro
                historico = remover_ultima_mensagem(historico)
