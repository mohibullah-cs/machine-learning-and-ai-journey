"""Control how many nearest documents are returned with top-k retrieval."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(
        name="top_k_demo",
        metadata={"hnsw:space": "cosine"}
    )
    collection.upsert(
        ids=["d1", "d2", "d3", "d4"],
        documents=[
            "Neural networks learn patterns from data.",
            "Vector search compares embedding representations.",
            "Python is a general-purpose programming language.",
            "A database organizes and retrieves information."
        ]
    )

    query = "How does semantic vector retrieval work?"
    top_k = 2
    results = collection.query(
        query_texts=[query],
        n_results=top_k,
        include=["documents", "distances"]
    )
    print(f"Top {top_k} results for: {query}")
    for rank, (doc, distance) in enumerate(
        zip(results["documents"][0], results["distances"][0]), start=1
    ):
        print(f"{rank}. {doc} (distance: {distance:.4f})")

if __name__ == "__main__":
    main()
