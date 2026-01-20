import os
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

COLLECTION = os.getenv("QDRANT_COLLECTION")

def init_qdrant(size):
    if COLLECTION not in [c.name for c in client.get_collections().collections]:
        client.create_collection(
            collection_name=COLLECTION,
            vectors_config=VectorParams(size=size, distance=Distance.COSINE)
        )

def upsert_chunks(text, file_type):
    vec = client._client.embeddings.create
    client.upsert(
        collection_name=COLLECTION,
        points=[{
            "id": str(hash(text)),
            "vector": vec,
            "payload": {
                "text": text,
                "file_type": file_type
            }
        }]
    )

def search_chunks(query_vec):
    return client.search(
        collection_name=COLLECTION,
        query_vector=query_vec,
        limit=5
    )
