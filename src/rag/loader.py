from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document


def charger_documents(dossier: str) -> list[Document]:
    """Charge tous les PDF et Markdown d'un dossier."""
    docs = []
    chemin = Path(dossier)

    for fichier in chemin.iterdir():
        if fichier.suffix == ".pdf":
            loader = PyPDFLoader(str(fichier))
            docs.extend(loader.load())
        elif fichier.suffix in (".md", ".txt"):
            loader = TextLoader(str(fichier), encoding="utf-8")
            docs.extend(loader.load())

    print(f"✅ {len(docs)} page(s) chargée(s) depuis {dossier}")
    return docs