import chromadb
from embeddings import get_embedding

client = chromadb.PersistentClient(path="vectordb")
collection = client.get_collection("contracts")

def retrieve(query, k=5):
    embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=k
    )

    return results