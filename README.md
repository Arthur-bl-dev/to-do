# 📝 API de Gerenciamento de Tarefas (To-Do)

Uma API REST moderna para gerenciamento de tarefas construída com FastAPI, incluindo categorização automática usando processamento de linguagem natural e cache com Redis.

## 🚀 Funcionalidades

- ✅ **CRUD completo de tarefas** - Criar, ler, atualizar e deletar tarefas
- 🤖 **Categorização automática** - Extrai automaticamente a categoria da tarefa usando NLP (TF-IDF)
- ⚡ **Cache com Redis** - Melhora a performance com cache de consultas frequentes
- 📊 **Status de tarefas** - Suporte para diferentes status: `pending`, `in_progress`, `completed`, `cancelled`
- 🐳 **Containerização** - Pronto para executar com Docker e Docker Compose

## 🛠️ Tecnologias Utilizadas

- **FastAPI** - Framework web moderno e rápido para Python
- **TinyDB** - Banco de dados JSON leve e simples
- **Redis** - Sistema de cache em memória
- **scikit-learn** - Machine Learning para categorização (TF-IDF)
- **NLTK** - Processamento de linguagem natural
- **Docker** - Containerização da aplicação
- **Uvicorn** - Servidor ASGI de alta performance

## 📋 Pré-requisitos

- Python 3.12+ (ou Docker)
- Docker e Docker Compose (opcional, mas recomendado)
- Redis (se executar localmente sem Docker)

## 🔧 Instalação

### Opção 1: Usando Docker (Recomendado)

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd to-do
```

2. Execute com Docker Compose:
```bash
docker-compose up --build
```

A API estará disponível em `http://localhost:8000`

### Opção 2: Instalação Local

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd to-do
```

2. Crie um ambiente virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Baixe os recursos do NLTK:
```bash
python -c "import nltk; nltk.download('stopwords')"
```

5. Certifique-se de que o Redis está rodando:
```bash
# Com Docker
docker run -d -p 6379:6379 redis:7
```

6. Execute a aplicação:
```bash
uvicorn app.main:app --reload
```

Ou usando o Makefile:
```bash
make run
```

## 📚 Endpoints da API

### Base URL
```
http://localhost:8000
```

### Endpoints Disponíveis

#### `GET /`
Retorna uma mensagem de boas-vindas.

**Resposta:**
```json
{
  "success": true,
  "message": "Hello World"
}
```

#### `POST /tasks`
Cria uma nova tarefa.

**Body:**
```json
{
  "title": "Fazer compras",
  "description": "Comprar leite, pão e ovos no supermercado"
}
```

**Resposta:**
```json
{
  "success": true,
  "id": "abc123xyz"
}
```

#### `GET /tasks`
Retorna todas as tarefas.

**Resposta:**
```json
{
  "success": true,
  "data": [
    {
      "id": "abc123xyz",
      "title": "Fazer compras",
      "description": "Comprar leite, pão e ovos",
      "status": "pending",
      "category": "compras",
      "createdAt": "2024-01-01T10:00:00",
      "updatedAt": "2024-01-01T10:00:00"
    }
  ]
}
```

#### `GET /tasks/{taskId}`
Retorna uma tarefa específica pelo ID.

**Resposta:**
```json
{
  "success": true,
  "data": {
    "id": "abc123xyz",
    "title": "Fazer compras",
    "description": "Comprar leite, pão e ovos",
    "status": "pending",
    "category": "compras",
    "createdAt": "2024-01-01T10:00:00",
    "updatedAt": "2024-01-01T10:00:00"
  }
}
```

#### `PUT /tasks/{taskId}`
Atualiza uma tarefa existente.

**Body:**
```json
{
  "title": "Fazer compras atualizado",
  "description": "Comprar leite, pão, ovos e queijo"
}
```

**Resposta:**
```json
{
  "success": true,
  "id": "abc123xyz"
}
```

#### `PUT /tasks/{taskId}/status`
Atualiza o status de uma tarefa.

**Body:**
```json
"completed"
```

**Status possíveis:** `pending`, `in_progress`, `completed`, `cancelled`

**Resposta:**
```json
{
  "success": true,
  "id": "abc123xyz"
}
```

#### `DELETE /tasks/{taskId}`
Remove uma tarefa.

**Resposta:**
```json
{
  "success": true
}
```

## 📁 Estrutura do Projeto

```
to-do/
├── app/
│   ├── __pycache__/
│   ├── main.py              # Aplicação FastAPI principal
│   ├── redis_client.py      # Cliente Redis
│   └── clustering.py        # Lógica de categorização NLP
├── db.json                  # Banco de dados TinyDB
├── docker-compose.yml       # Configuração Docker Compose
├── Dockerfile               # Imagem Docker
├── Makefile                 # Comandos úteis
├── requirements.txt         # Dependências Python
└── README.md                # Este arquivo
```

## 🎯 Como Funciona a Categorização Automática

A API utiliza processamento de linguagem natural (NLP) para extrair automaticamente a categoria de cada tarefa:

1. **TF-IDF Vectorization**: Analisa o título e descrição da tarefa
2. **Stopwords em Português**: Remove palavras comuns que não agregam significado
3. **Extração de Palavra-chave**: Identifica a palavra ou frase mais relevante
4. **Categoria Gerada**: A palavra-chave mais relevante se torna a categoria

**Exemplo:**
- Tarefa: "Fazer compras no supermercado"
- Categoria gerada: "compras"

## 🔄 Cache

A API utiliza Redis para cache de consultas frequentes:
- Cache de tarefas individuais: 60 segundos
- Cache de lista de todas as tarefas: 60 segundos
- Cache é invalidado automaticamente ao criar, atualizar ou deletar tarefas

## 🧪 Testando a API

Você pode testar a API usando:

1. **Documentação interativa do FastAPI:**
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

2. **cURL:**
```bash
# Criar tarefa
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Estudar Python", "description": "Revisar conceitos de FastAPI"}'

# Listar tarefas
curl "http://localhost:8000/tasks"
```

## 📝 Comandos Makefile

```bash
make run      # Executa a aplicação em modo desenvolvimento
make install  # Instala as dependências
make freeze   # Atualiza o requirements.txt
make delete   # Remove arquivos temporários
```

## 🐳 Docker

### Build da imagem:
```bash
docker build -t todo-api .
```

### Executar container:
```bash
docker run -p 8000:8000 todo-api
```

### Executar com Docker Compose:
```bash
docker-compose up -d
```

### Parar os containers:
```bash
docker-compose down
```

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👨‍💻 Autor

Desenvolvido como projeto de estudo em Python.

