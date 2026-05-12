# 🤖 RAG Documents — Chatbot sur tes documents personnels

> Pose des questions en langage naturel sur tes propres PDF et Markdown.
> Le système répond en citant ses sources, sans halluciner.

## 📸 Démo

![img.png](img.png)

## 🧠 Architecture

```mermaid
flowchart TD
    A[📁 Documents\nPDF & Markdown] --> B[loader.py\nChargement]
    B --> C[chunker.py\nDécoupage en chunks\n~500 caractères]
    C --> D[embedder.py\nMistral embed API\nVecteurs 1024 dims]
    D --> E[(ChromaDB\nBase vectorielle locale)]

    F[👤 Question utilisateur] --> G[embedder.py\nVectorisation\nde la question]
    G --> H[retriever.py\nRecherche sémantique\nTop-3 chunks]
    E --> H
    H --> I[generator.py\nClaude Sonnet\nPrompt + contexte]
    I --> J[💬 Réponse\navec citations sources]

    style A fill:#f0f4ff,stroke:#4a6fa5
    style E fill:#fff3e0,stroke:#f57c00
    style J fill:#e8f5e9,stroke:#388e3c
```

## ⚙️ Stack technique

- **Python 3.11+** avec layout `src/` et `pyproject.toml`
- **LangChain** — orchestration du pipeline RAG
- **Mistral AI** — génération des embeddings (`mistral-embed`) et des réponses
- **ChromaDB** — base vectorielle locale

## 🚀 Installation en 5 minutes

\```bash
# 1. Clone le projet
git clone https://github.com/RedouanTayaa/rag-documents.git

cd rag-documents

# 2. Installe les dépendances
uv sync

# 3. Configure les clés API
cp .env.example .env
# Édite .env avec tes clés et ton modèle Mistral
\```

## 📖 Usage

\```bash
# Indexer tes documents (à faire une seule fois)
python main.py ingerer

# Poser une question
python main.py "Quelle est la conclusion du document X ?"
\```

## 📁 Structure du projet

\```
rag-documents/
├── src/rag/
│   ├── loader.py       # Chargement PDF & Markdown
│   ├── chunker.py      # Découpage en chunks
│   ├── embedder.py     # Embeddings Mistral + ChromaDB
│   ├── retriever.py    # Recherche sémantique
│   └── generator.py    # Génération Mistral avec citations
├── documents/          # Tes fichiers à interroger
├── main.py             # Point d'entrée CLI
└── pyproject.toml
\```

## 🔑 Variables d'environnement

Crée un fichier `.env` à la racine :

\```
MISTRAL_API_KEY=...
MISTRAL_MODEL=...
\```
