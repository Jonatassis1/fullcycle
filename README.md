# Ingestão e Busca Semântica com LangChain e Postgres

Faz a ingestão de um PDF em um PostgreSQL com pgVector e responde perguntas no terminal usando somente o conteúdo do documento.

## Pré-requisitos

- Python 3.12
- Docker e Docker Compose
- Chave de API do Google (Gemini) ou da OpenAI

## Instalação

```bash
python -m venv venv
source venv/bin/activate        # Windows (PowerShell): .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env            # preencha GOOGLE_API_KEY ou OPENAI_API_KEY
```

## Execução

```bash
docker compose up -d            # 1. sobe o banco
python src/ingest.py            # 2. grava o PDF no banco
python src/chat.py              # 3. abre o chat
```

## Como funciona

- `ingest.py`: divide o PDF em trechos de 1000 caracteres (overlap de 150), gera os embeddings e grava no pgVector. Cada execução recria a collection.
- `search.py`: busca os 10 trechos mais próximos da pergunta e monta o prompt.
- `chat.py`: interface de linha de comando.
- `config.py`: variáveis de ambiente, modelos e conexão.

Perguntas sem resposta no documento retornam: "Não tenho informações necessárias para responder sua pergunta."

## Troca de modelo de embeddings

Modelos diferentes geram vetores incompatíveis. Ao trocar, apague o volume e refaça a ingestão:

```bash
docker compose down -v
docker compose up -d
python src/ingest.py
```
