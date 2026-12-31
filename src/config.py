"""Configuração compartilhada entre a ingestão e a busca."""
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_postgres import PGVector

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def env(name, default=""):
    """Variável de ambiente; valor vazio no .env conta como ausente."""
    return os.getenv(name) or default


def provider():
    """Gemini tem prioridade quando as duas chaves estão preenchidas."""
    if env("GOOGLE_API_KEY"):
        return "google"
    if env("OPENAI_API_KEY"):
        return "openai"
    raise RuntimeError("Preencha GOOGLE_API_KEY ou OPENAI_API_KEY no arquivo .env")


def get_embeddings():
    if provider() == "google":
        from langchain_google_genai import GoogleGenerativeAIEmbeddings

        return GoogleGenerativeAIEmbeddings(
            model=env("GOOGLE_EMBEDDING_MODEL", "models/gemini-embedding-2")
        )

    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(model=env("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"))


def get_llm():
    if provider() == "google":
        from langchain_google_genai import ChatGoogleGenerativeAI

        return ChatGoogleGenerativeAI(model=env("GOOGLE_LLM_MODEL", "gemini-3.5-flash-lite"))

    from langchain_openai import ChatOpenAI

    return ChatOpenAI(model=env("OPENAI_LLM_MODEL", "gpt-6-luna"))


def get_store(**kwargs):
    return PGVector(
        embeddings=get_embeddings(),
        collection_name=env("PG_VECTOR_COLLECTION_NAME", "documentos"),
        connection=env("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/rag"),
        use_jsonb=True,
        **kwargs,
    )
