# Chatbot com LangChain e Groq

## Resumo

Sistema de chatbot inteligente desenvolvido em Python que integra a API Groq para processamento de linguagem natural. O projeto oferece uma interface web responsiva (Streamlit) e interface CLI, com suporte a múltiplos modos de conversa que adaptam o comportamento do modelo através de prompts contextualizados.

---

## Stack Tecnológico

| Tecnologia | Propósito |
|-----------|----------|
| **Python 3.10+** | Linguagem principal |
| **LangChain** | Framework para orquestração de LLMs |
| **Groq API** | Modelo Llama 3.3 70B para processamento de linguagem |
| **Streamlit** | Interface web interativa |
| **python-dotenv** | Gerenciamento de variáveis de ambiente |

---

## Pré-requisitos e Configuração do Ambiente

### Requisitos do Sistema
- Python 3.10 ou superior
- pip (gerenciador de pacotes)
- Chave de API válida do Groq (grátis em [console.groq.com](https://console.groq.com))

### Passo 1: Clonar/Baixar o Projeto
```bash
cd seu-diretorio/Chatbot-Langchain
```

### Passo 2: Criar Ambiente Virtual (Recomendado)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/MacOS
source venv/bin/activate
```

### Passo 3: Instalar Dependências
```bash
pip install -r requirements.txt
```

### Passo 4: Configurar Variáveis de Ambiente
1. Copie o arquivo `.env.example` para `.env`:
```bash
cp .env.example .env
```

2. Abra o arquivo `.env` e adicione sua chave de API do Groq:
```
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
```

---

## Como Iniciar a Aplicação

### Opção 1: Interface Web (Recomendado)
```bash
streamlit run streamlit_app.py
```
A aplicação abrirá automaticamente em `http://localhost:8501`

### Opção 2: Interface Terminal
```bash
python main.py
```

---

## Como Usar

### Interface Web (Streamlit)
1. Selecione um modo de conversa na barra lateral
2. Digite sua mensagem no campo de entrada
3. Clique em "Enviar" ou pressione Enter
4. Aguarde a resposta do chatbot
5. Use "Limpar conversa" para resetar o histórico

### Modos Disponíveis
- **Assistente**: Conversa geral e amigável para qualquer assunto
- **Resumidor**: Especializado em resumir textos e informações
- **Humorista engraçado**: Responde com humor, ironia e piadas

### Funcionalidades Principais
- ✓ Histórico de conversa persistente durante a sessão
- ✓ Alternância entre modos sem perder contexto
- ✓ Limitação automática de histórico (últimas 10 mensagens)
- ✓ Tratamento de erros com mensagens amigáveis
- ✓ Indicador de processamento ("Pensando...")

---

## Estrutura do Projeto

```
.
├── src/
│   ├── chatbot.py          # Definição dos modos e lógica principal
│   ├── llm.py              # Inicialização e configuração do modelo Groq
│   └── history.py          # Funções de gerenciamento do histórico de mensagens
├── main.py                 # Ponto de entrada para interface CLI
├── streamlit_app.py        # Ponto de entrada para interface web
├── requirements.txt        # Dependências do projeto
├── .env.example            # Template de variáveis de ambiente
└── README.md               # Este arquivo
```

### Detalhes dos Módulos

**src/chatbot.py**
- Define os modos de conversa disponíveis (Assistente, Resumidor, Explicador de Código)
- Função `mostrar_menu()`: Interface de seleção de modo (CLI)
- Função `iniciar_chatbot()`: Loop principal de conversação

**src/llm.py**
- Configuração da conexão com a API Groq
- Inicialização do modelo Llama 3.3 70B
- Tratamento de erros de conexão

**src/history.py**
- `criar_historico()`: Inicializa histórico com system prompt
- `adicionar_mensagem()`: Adiciona mensagens do usuário ao histórico
- `limitar_historico()`: Mantém apenas as últimas 10 mensagens + system prompt
- `remover_ultima_mensagem()`: Remove a última mensagem em caso de erro

---

## Detalhes Técnicos

- **Modelo LLM**: Llama 3.3 70B Versatile (Groq)
- **Temperatura**: 0.7 (balanceamento entre criatividade e consistência)
- **Limite de Histórico**: 10 mensagens (otimizado para custo e performance)
- **Tratamento de Erros**: Remove mensagem do histórico se a API falhar

---
