"""Demonstrate that ChromaDB data remains available after reopening."""
import chromadb

DB_PATH = "./chroma_data"
COLLECTION_NAME = "persistence_demo"

def main():
    client = chromadb.PersistentClient(path=DB_PATH)
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    collection.upsert(
        ids=["persistent-1"],
        documents=["This record is stored on disk by ChromaDB."],
        metadatas=[{"source": "persistence_demo"}]
    )
    print("Saved record. Current count:", collection.count())

    # Reopen the same database path to read persisted data.
    reopened_client = chromadb.PersistentClient(path=DB_PATH)
    reopened_collection = reopened_client.get_collection(COLLECTION_NAME)
    result = reopened_collection.get(
        ids=["persistent-1"], include=["documents", "metadatas"]
    )
    print("Retrieved after reopening:", result)

if __name__ == "__main__":
    main()
