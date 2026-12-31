"""Busca os trechos mais relevantes e responde somente com base neles."""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from config import get_llm, get_store

PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

def search_prompt(question=None):
    """Sem pergunta, devolve a função que responde; com pergunta, devolve a resposta."""
    store = get_store()
    chain = PromptTemplate.from_template(PROMPT_TEMPLATE) | get_llm() | StrOutputParser()

    def answer(pergunta):
        results = store.similarity_search_with_score(pergunta, k=10)
        contexto = "\n\n".join(doc.page_content for doc, _score in results)
        return chain.invoke({"contexto": contexto, "pergunta": pergunta}).strip()

    if question is None:
        return answer
    return answer(question)
