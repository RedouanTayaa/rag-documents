from src.rag.loader import charger_documents
from src.rag.chunker import chunker_documents
from src.rag.embedder import creer_base_vectorielle, charger_base_vectorielle
from src.rag.retriever import rechercher
from src.rag.generator import generer_reponse

import os

def ingerer(dossier: str = "documents"):
    """Charge, découpe et indexe les documents (à faire une seule fois)."""
    docs = charger_documents(dossier)
    chunks = chunker_documents(docs)
    creer_base_vectorielle(chunks)
    print("✅ Ingestion terminée.")

def demander(question: str):
    """Pose une question sur les documents indexés."""
    base = charger_base_vectorielle()
    print(f"\n🔍 Recherche pour : {question}")
    chunks = rechercher(base, question)
    reponse = generer_reponse(question, chunks)
    print(f"\n💬 Réponse :\n{reponse}")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Usage : python main.py ingerer | python main.py 'ta question'")
        sys.exit(1)

    if sys.argv[1] == "ingerer":
        ingerer()
    else:
        demander(" ".join(sys.argv[1:]))

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
