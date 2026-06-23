import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

PDF_DIR = os.path.join(os.path.dirname(__file__), "../data/pdfs")
DB_DIR  = os.path.join(os.path.dirname(__file__), "../data/chroma_db")


def carregar_rag():
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    if os.path.exists(DB_DIR) and os.listdir(DB_DIR):
        db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
        return db

    arquivos = [f for f in os.listdir(PDF_DIR) if f.endswith((".pdf", ".txt"))]
    if not arquivos:
        return None

    docs = []
    for arquivo in arquivos:
        caminho = os.path.join(PDF_DIR, arquivo)
        if arquivo.endswith(".pdf"):
            loader = PyPDFLoader(caminho)
        else:
            loader = TextLoader(caminho, encoding="utf-8")
        docs.extend(loader.load())

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(docs)

    db = Chroma.from_documents(chunks, embeddings, persist_directory=DB_DIR)
    return db


def consultar_rag(db, query: str, k: int = 4) -> str:
    if db is None:
        return "Base de bulário não carregada. Usando apenas conhecimento do modelo."

    resultados = db.similarity_search(query, k=k)
    if not resultados:
        return "Nenhuma informação encontrada no bulário para este medicamento."

    trechos = []
    for i, doc in enumerate(resultados, 1):
        fonte = os.path.basename(doc.metadata.get("source", "desconhecido"))
        trechos.append(f"[Trecho {i} — {fonte}]\n{doc.page_content}")

    return "\n\n".join(trechos)