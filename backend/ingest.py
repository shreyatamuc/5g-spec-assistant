from pathlib import Path
from docx import Document
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct


DOCX_PATH = Path("../data/specs/38331-j20.docx")
model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(host="localhost", port=6333)
COLLECTION_NAME = "spec_chunks"


def extract_text_from_docx(docx_path: Path) -> str:
    doc = Document(str(docx_path))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


def chunk_text(text: str, chunk_size: int = 1200, overlap: int = 200):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


client.recreate_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)


if __name__ == "__main__":
    text = extract_text_from_docx(DOCX_PATH)
    print(text[:2000])

    chunks = chunk_text(text)
    print("Total chunks:", len(chunks))
    print(chunks[0][:1000])

    embedding = model.encode(chunks[0]).tolist()
    print(len(embedding))

    BATCH_SIZE = 100
    points = []

    for i, chunk in enumerate(chunks):
        vector = model.encode(chunk).tolist()
        points.append(
            PointStruct(
                id=i,
                vector=vector,
                payload={
                    "text": chunk,
                    "source": "38.331",
                    "section": "unknown"
                }
            )
        )

    for i in range(0, len(points), BATCH_SIZE):
        batch = points[i:i + BATCH_SIZE]
        client.upsert(collection_name=COLLECTION_NAME, points=batch)
        print(f"Uploaded batch {i} to {i + len(batch)}")

    print("All chunks uploaded")