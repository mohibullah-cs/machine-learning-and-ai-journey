"""Perform semantic similarity search with ChromaDB's embedding function."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(
        name="semantic_search_demo",
        metadata={"hnsw:space": "cosine"}
    )
    collection.upsert(
        ids=["doc-1", "doc-2", "doc-3"],
        documents=[
            "Python is useful for building APIs and backend services.",
            "A vector database stores numerical representations of content.",
            "Chess improves calculation and strategic thinking."
        ],
        metadatas=[
            {"category": "programming"},
            {"category": "AI"},
            {"category": "chess"}
        ]
    )

    results = collection.query(
        query_texts=["How can I store embeddings for an AI application?"],
        n_results=3,
        include=["documents", "metadatas", "distances"]
    )
    for doc_id, document, metadata, distance in zip(
        results["ids"][0], results["documents"][0],
        results["metadatas"][0], results["distances"][0]
    ):
        print(f"\nID: {doc_id}\nDocument: {document}")
        print(f"Metadata: {metadata}\nCosine distance: {distance:.4f}")

if __name__ == "__main__":
    main()
