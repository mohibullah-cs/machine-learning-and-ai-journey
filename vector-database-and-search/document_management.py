"""Add, retrieve, update, and delete documents in ChromaDB."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    collection = client.get_or_create_collection(name="document_management")

    collection.upsert(
        ids=["python-1", "ai-1"],
        documents=[
            "Python is widely used for backend development.",
            "Vector search retrieves semantically similar content."
        ],
        metadatas=[
            {"topic": "Python", "level": "beginner"},
            {"topic": "AI", "level": "intermediate"}
        ]
    )

    print("After adding:", collection.get(
        ids=["python-1", "ai-1"], include=["documents", "metadatas"]
    ))

    collection.update(
        ids=["python-1"],
        metadatas=[{"topic": "Python", "level": "updated"}]
    )
    print("After update:", collection.get(
        ids=["python-1"], include=["metadatas"]
    ))

    collection.delete(ids=["ai-1"])
    print("Remaining documents:", collection.count())

if __name__ == "__main__":
    main()
