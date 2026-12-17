"""Connect to a persistent ChromaDB database and create a collection."""
import chromadb

def create_collection(path="./chroma_data", name="learning_documents"):
    client = chromadb.PersistentClient(path=path)
    collection = client.get_or_create_collection(
        name=name,
        metadata={"hnsw:space": "cosine"}
    )
    return client, collection

if __name__ == "__main__":
    client, collection = create_collection()
    print("ChromaDB is ready.")
    print("Collection:", collection.name)
    print("Existing documents:", collection.count())
