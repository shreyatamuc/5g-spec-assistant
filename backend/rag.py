from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
import requests

COLLECTION_NAME = "spec_chunks"

client = QdrantClient(host="localhost", port=6333)
embed_model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_chunks(query: str, limit: int = 5):
    query_vector = embed_model.encode(query).tolist()
    response = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=limit
    )
    return response.points


def ask_ollama(prompt: str, model: str = "qwen2.5:3b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )
    response.raise_for_status()
    return response.json()["response"]


def answer_query(query: str):
    results = retrieve_chunks(query, limit=5)

    context_blocks = []
    citations = []

    for i, hit in enumerate(results, 1):
        payload = hit.payload
        text = payload.get("text", "")
        source = payload.get("source", "unknown")
        section = payload.get("section", "unknown")

        context_blocks.append(f"[Chunk {i} | {source} | {section}]\n{text}")
        citations.append({
            "chunk_id": i,
            "source": source,
            "section": section,
            "text_preview": text[:300]
        })

    context = "\n\n".join(context_blocks)

    prompt = f"""
You are a strict 5G specification assistant.

ONLY use the provided context.
DO NOT add outside knowledge.
If unsure, say: "Not found in provided spec."

Question:
{query}

Context:
{context}

Answer clearly and concisely.
Then give bullet points.
Then cite chunk numbers.
"""

    answer = ask_ollama(prompt)

    return {
        "answer": answer,
        "citations": citations
    }


if __name__ == "__main__":
    result = answer_query("Explain RRC Reconfiguration")
    print("\nANSWER:\n")
    print(result["answer"])
    print("\nCITATIONS:\n")
    for citation in result["citations"]:
        print(citation)