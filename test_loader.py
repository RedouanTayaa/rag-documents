from src.rag.loader import charger_documents
from src.rag.chunker import chunker_documents
from src.rag.embedder import creer_base_vectorielle

docs = charger_documents("documents")
chunks = chunker_documents(docs)
base = creer_base_vectorielle(chunks)

# Vérifie avec une recherche manuelle
resultats = base.similarity_search("Dans le contrat, est ce que les parties sont indépendantes ?", k=3)
for i, r in enumerate(resultats):
    print(f"\n--- Résultat {i+1} ---")
    print(r.page_content[:200])
    print(f"Source : {r.metadata}")