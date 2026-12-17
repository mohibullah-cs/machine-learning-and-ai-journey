"""Filter cosine-distance search results using a chosen threshold."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(
        name="threshold_demo",
        metadata={"hnsw:space": "cosine"}
    )
    collection.upsert(
        ids=["r1", "r2", "r3"],
        documents=[
            "Embeddings help represent text for semantic search.",
            "A vector index organizes vectors for retrieval.",
            "The weather is sunny today."
        ]
    )

    results = collection.query(
        query_texts=["How do embeddings support vector search?"],
        n_results=3,
        include=["documents", "distances"]
    )

    # For cosine distance, smaller values indicate closer vectors.
    max_distance = 0.45
    print(f"Accepted results (cosine distance <= {max_distance}):")
    for doc, distance in zip(
        results["documents"][0], results["distances"][0]
    ):
        if distance <= max_distance:
            print(f"- {doc} (distance: {distance:.4f})")
        else:
            print(f"Skipped: {doc} (distance: {distance:.4f})")

if __name__ == "__main__":
    main()
