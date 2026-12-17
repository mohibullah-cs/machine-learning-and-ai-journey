"""Combine semantic search with metadata filtering in ChromaDB."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(
        name="metadata_filter_demo",
        metadata={"hnsw:space": "cosine"}
    )
    collection.upsert(
        ids=["p1", "p2", "a1", "a2"],
        documents=[
            "Python supports backend API development.",
            "Python can automate repetitive tasks.",
            "Embeddings represent text as numerical vectors.",
            "Vector databases support semantic retrieval."
        ],
        metadatas=[
            {"category": "Python", "level": "beginner"},
            {"category": "Python", "level": "advanced"},
            {"category": "AI", "level": "beginner"},
            {"category": "AI", "level": "advanced"}
        ]
    )

    results = collection.query(
        query_texts=["Learn about programming with Python"],
        n_results=4,
        where={"category": "Python"},
        include=["documents", "metadatas", "distances"]
    )
    print("Filtered results:")
    for doc_id, doc, metadata in zip(
        results["ids"][0], results["documents"][0], results["metadatas"][0]
    ):
        print(doc_id, "-", doc, metadata)

if __name__ == "__main__":
    main()
