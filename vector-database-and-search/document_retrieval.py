"""Retrieve documents by ID and by semantic query."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(name="retrieval_demo")
    collection.upsert(
        ids=["kb-1", "kb-2", "kb-3"],
        documents=[
            "FastAPI is a Python framework for building APIs.",
            "ChromaDB stores and searches vector embeddings.",
            "Git tracks changes in source code."
        ],
        metadatas=[
            {"topic": "backend"},
            {"topic": "vector database"},
            {"topic": "development tools"}
        ]
    )

    by_id = collection.get(
        ids=["kb-2"], include=["documents", "metadatas"]
    )
    print("Direct ID retrieval:", by_id)

    by_meaning = collection.query(
        query_texts=["Which tool can store vector embeddings?"],
        n_results=2,
        include=["documents", "metadatas", "distances"]
    )
    print("\nSemantic retrieval:", by_meaning)

if __name__ == "__main__":
    main()
