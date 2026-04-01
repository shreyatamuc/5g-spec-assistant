from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

COLLECTION_NAME = "spec_chunks"

client = QdrantClient(host="localhost", port=6333)
model = SentenceTransformer("all-MiniLM-L6-v2")

query = "Explain RRC Reconfiguration"
query_vector = model.encode(query).tolist()

response = client.query_points(
    collection_name=COLLECTION_NAME,
    query=query_vector,
    limit=5
)

results = response.points

for i, hit in enumerate(results, 1):
    print(f"\n--- Result {i} ---")
    print("Score:", hit.score)
    print("Source:", hit.payload.get("source"))
    print(hit.payload.get("text", "")[:1000])