"""Lê o PDF, divide em trechos e grava os vetores no pgVector."""
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import ROOT, env, get_store


def load_chunks():
    path = Path(env("PDF_PATH", "document.pdf"))
    if not path.is_absolute():
        path = ROOT / path
    if not path.is_file():
        raise FileNotFoundError(f"PDF não encontrado: {path}")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    return splitter.split_documents(PyPDFLoader(str(path)).load())


def ingest_pdf():
    chunks = load_chunks()
    if not chunks:
        raise RuntimeError("O PDF não tem texto extraível.")

    # Recria a collection: rodar de novo não duplica os trechos.
    store = get_store(pre_delete_collection=True)
    store.add_documents(chunks, ids=[f"doc-{i}" for i in range(len(chunks))])
    print(f"{len(chunks)} trechos gravados no banco.")


if __name__ == "__main__":
    ingest_pdf()
