import os
from langchain_core.documents import Document
from langchain_mistralai import MistralAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()


def creer_base_vectorielle(chunks: list[Document],
                           dossier_persistance: str = "./chroma_db") -> Chroma:
    """Génère les embeddings avec Mistral et les stocke dans ChromaDB."""

    embeddings = MistralAIEmbeddings(
        model="mistral-embed",
        api_key=os.getenv("MISTRAL_API_KEY"),
    )

    print("⏳ Génération des embeddings en cours...")
    base = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=dossier_persistance,
    )

    print(f"✅ {len(chunks)} chunks stockés dans ChromaDB ({dossier_persistance})")
    return base


def charger_base_vectorielle(dossier_persistance: str = "./chroma_db") -> Chroma:
    """Recharge une base existante sans régénérer les embeddings."""

    embeddings = MistralAIEmbeddings(
        model="mistral-embed",
        api_key=os.getenv("MISTRAL_API_KEY"),
    )

    return Chroma(
        persist_directory=dossier_persistance,
        embedding_function=embeddings,
    )
