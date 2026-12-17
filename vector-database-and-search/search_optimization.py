"""Apply practical controls to a ChromaDB search request."""
import time
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(
        name="optimization_demo",
        metadata={"hnsw:space": "cosine"}
    )
    collection.upsert(
        ids=[f"note-{i}" for i in range(1, 6)],
        documents=[
            "Python is used to build backend services.",
            "FastAPI makes it easier to create web APIs.",
            "Embeddings capture semantic information from text.",
            "ChromaDB provides vector storage and retrieval.",
            "Chess is a strategy board game."
        ],
        metadatas=[
            {"area": "backend"}, {"area": "backend"},
            {"area": "AI"}, {"area": "AI"}, {"area": "hobby"}
        ]
    )

    query = "Tools for semantic retrieval in AI applications"
    start = time.perf_counter()
    results = collection.query(
        query_texts=[query],
        n_results=3,                 # Avoid retrieving more than needed.
        where={"area": "AI"},        # Narrow the candidate set by metadata.
        include=["documents", "distances"]
    )
    elapsed_ms = (time.perf_counter() - start) * 1000

    print(f"Search completed in {elapsed_ms:.2f} ms (single local run).")
    for doc, distance in zip(
        results["documents"][0], results["distances"][0]
    ):
        print(f"- {doc} | cosine distance: {distance:.4f}")

if __name__ == "__main__":
    main()
