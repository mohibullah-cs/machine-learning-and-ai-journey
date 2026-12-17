"""Create and inspect collections in ChromaDB."""
import chromadb

def main():
    client = chromadb.PersistentClient(path="./chroma_data")
    names_before = [item.name for item in client.list_collections()]
    print("Collections before:", names_before)

    collection = client.get_or_create_collection(
        name="knowledge_base",
        metadata={"hnsw:space": "cosine"}
    )
    print("Selected collection:", collection.name)
    print("Document count:", collection.count())

    print("Collections after:",
          [item.name for item in client.list_collections()])

if __name__ == "__main__":
    main()
