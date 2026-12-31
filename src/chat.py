"""Chat no terminal sobre o conteúdo do PDF."""
from search import search_prompt


def main():
    try:
        chain = search_prompt()
    except Exception as error:
        print(f"Não foi possível iniciar o chat: {error}")
        return

    print("Faça sua pergunta (digite 'sair' para encerrar).")
    while True:
        try:
            question = input("\nPERGUNTA: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if question.lower() in ("sair", "exit"):
            break
        if not question:
            continue

        try:
            print(f"RESPOSTA: {chain(question)}")
        except Exception as error:
            print(f"Erro ao responder: {error}")


if __name__ == "__main__":
    main()
