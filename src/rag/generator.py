import os
from langchain_core.documents import Document
from dotenv import load_dotenv
from mistralai.client import Mistral

load_dotenv()

client_mistral = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
model_mistral = os.getenv("MISTRAL_MODEL")


def construire_contexte(chunks: list[Document]) -> str:
    """Formate les chunks en un contexte lisible pour Claude."""
    parties = []
    for i, chunk in enumerate(chunks, 1):
        source = chunk.metadata.get("source", "source inconnue")
        page = chunk.metadata.get("page", "")
        ref = f"{source}, page {page + 1}" if page != "" else source
        parties.append(f"[Source {i} — {ref}]\n{chunk.page_content}")
    return "\n\n---\n\n".join(parties)


def generer_reponse(question: str, chunks: list[Document]) -> str:
    """Génère une réponse basée uniquement sur le contexte fourni."""

    if not chunks:
        return "Je n'ai pas trouvé d'informations pertinentes dans les documents fournis."

    contexte = construire_contexte(chunks)

    prompt = f"""Tu es un assistant qui répond aux questions en se basant UNIQUEMENT sur les documents fournis.
Si la réponse ne se trouve pas dans les documents, dis-le clairement.
Cite toujours tes sources en indiquant [Source X] dans ta réponse.

Documents disponibles :
{contexte}

Question : {question}

Réponse :"""

    reponse = client_mistral.chat.complete(
        model="mistral-small-latest",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}]
    )

    return reponse.choices[0].message.content