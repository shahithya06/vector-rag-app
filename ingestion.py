import json
import chromadb
from embeddings import get_embedding

client = chromadb.PersistentClient(path="vectordb")
collection = client.get_or_create_collection("contracts")

def ingest():
    with open("data/vendor_contracts.json") as f:
        contracts = json.load(f)

    for contract in contracts:
        vendor = contract["vendor_name"]
        jurisdiction = contract["jurisdiction"]

        for i, clause in enumerate(contract["clauses"]):
            embedding = get_embedding(clause["text"])

            collection.add(
                documents=[clause["text"]],
                embeddings=[embedding],
                metadatas=[{
                    "vendor": vendor,
                    "jurisdiction": jurisdiction,
                    "clause_type": clause["clause_type"]
                }],
                ids=[f"{vendor}_{i}"]
            )

if __name__ == "__main__":
    ingest()