"""Store, validate, update, and filter document metadata."""
class MetadataStore:
    def __init__(self):
        self.items = {}

    def add(self, document_id, metadata):
        if document_id in self.items:
            raise ValueError(f"{document_id} already exists.")
        if not isinstance(metadata, dict):
            raise TypeError("Metadata must be a dictionary.")
        self.items[document_id] = metadata.copy()

    def update(self, document_id, changes):
        if document_id not in self.items:
            raise KeyError(document_id)
        if not isinstance(changes, dict):
            raise TypeError("Changes must be a dictionary.")
        self.items[document_id].update(changes)

    def filter(self, **conditions):
        return {
            doc_id: metadata
            for doc_id, metadata in self.items.items()
            if all(metadata.get(key) == value for key, value in conditions.items())
        }

if __name__ == "__main__":
    store = MetadataStore()
    store.add("guide-1", {"category": "AI", "year": 2026, "level": "beginner"})
    store.add("guide-2", {"category": "Python", "year": 2025, "level": "beginner"})
    store.update("guide-2", {"year": 2026})
    print("AI documents:", store.filter(category="AI"))
    print("Published in 2026:", store.filter(year=2026))
