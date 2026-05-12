from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document


def rechercher(base: Chroma,
               question: str,
               k: int = 3) -> list[Document]:
    """Retourne les k chunks les plus pertinents pour la question."""

    resultats = base.similarity_search_with_score(question, k=k)

    # Filtre les résultats trop peu pertinents (score = distance, plus c'est bas mieux c'est)
    seuil = 1.2
    filtres = [(doc, score) for doc, score in resultats if score < seuil]

    if not filtres:
        print("⚠️  Aucun chunk suffisamment pertinent trouvé.")
        return []

    docs = [doc for doc, score in filtres]
    for doc, score in filtres:
        print(f"  📄 {doc.metadata.get('source', '?')} — score : {round(score, 3)}")

    return docs