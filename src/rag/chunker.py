from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunker_documents(docs: list[Document],
                       taille_chunk: int = 500,
                       chevauchement: int = 50) -> list[Document]:
    """Découpe les documents en chunks de taille fixe."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=taille_chunk,
        chunk_overlap=chevauchement,
        separators=["\n\n", "\n", ".", " ", ""],
    )

    chunks = splitter.split_documents(docs)
    print(f"✅ {len(docs)} page(s) → {len(chunks)} chunk(s)")
    return chunks