# API de Chat com Ollama + Strands Agents

API FastAPI que implementa um agente de IA integrado com Ollama para processar requisições de chat e executar operações matemáticas.

## 🚀 Pré-requisitos

- Python 3.9+
- Ollama executando localmente (https://ollama.com/)
- Um modelo LLM instalado (ex: `llama2`, `mistral`)

## 📋 Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/DenisVitor/dream-squad-desafio.git
cd dream-squad-desafio
```

### 2. Criar ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e ajuste conforme necessário:

```bash
cp .env.example .env
```

**Variáveis obrigatórias:**
- `OLLAMA_BASE_URL`: URL da API do Ollama (padrão: http://localhost:11434)
- `OLLAMA_MODEL`: Nome do modelo LLM a usar
- `AWS_ACCESS_KEY_ID`: Chave de acesso da AWS
- `AWS_SECRET_ACCESS_KEY`: Chave secreta de acesso da AWS
- `AWS_REGION`: Região AWS


### 5. Executar a aplicação

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em: `http://localhost:8000`

## 📡 Teste

É recomendável utilizar uma ferramenta como a Insomnia ou Postman, contudo, 
senão tiver acesso, teste localmente via comando: 

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Quanto é 1234 * 5678?"}'
```

Resposta esperada:
```json
{
  "response": "7006652"
}
```