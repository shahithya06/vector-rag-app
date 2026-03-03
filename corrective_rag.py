from retrieval import retrieve

SIMILARITY_THRESHOLD = 0.60

def corrective_retrieve(query):
    results = retrieve(query)

    docs = results["documents"][0]
    metadata = results["metadatas"][0]
    distances = results["distances"][0]

    filtered = []

    for doc, meta, dist in zip(docs, metadata, distances):
        confidence = 1 - dist

        if confidence >= SIMILARITY_THRESHOLD:
            filtered.append((doc, meta, confidence))

    # If low confidence, retry with boosted query
    if not filtered:
        boosted_query = query + " liability indemnity clause risk"
        results = retrieve(boosted_query)

        docs = results["documents"][0]
        metadata = results["metadatas"][0]

        for doc, meta in zip(docs, metadata):
            filtered.append((doc, meta, 0.5))

    return filtered