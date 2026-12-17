"""A small in-memory store for text and its vector embeddings."""
from dataclasses import dataclass
from typing import Any
import numpy as np

@dataclass
class VectorRecord:
    record_id: str
    text: str
    embedding: np.ndarray
    metadata: dict[str, Any]

class VectorStorage:
    def __init__(self):
        self.records: dict[str, VectorRecord] = {}

    def add(self, record_id: str, text: str, embedding, metadata=None):
        vector = np.asarray(embedding, dtype=np.float32)
        if vector.ndim != 1 or vector.size == 0:
            raise ValueError("Embedding must be a non-empty 1D vector.")
        if not np.isfinite(vector).all():
            raise ValueError("Embedding values must be finite.")
        if record_id in self.records:
            raise ValueError(f"Record '{record_id}' already exists.")
        self.records[record_id] = VectorRecord(
            record_id, text, vector, metadata or {}
        )

    def get(self, record_id: str) -> VectorRecord:
        return self.records[record_id]

    def delete(self, record_id: str):
        self.records.pop(record_id, None)

    def list_records(self):
        return list(self.records.values())

if __name__ == "__main__":
    store = VectorStorage()
    store.add("doc-1", "Vector databases store embeddings.", [0.2, 0.4, 0.8],
              {"topic": "vectors"})
    store.add("doc-2", "Python is a programming language.", [0.7, 0.1, 0.3],
              {"topic": "python"})
    for record in store.list_records():
        print(record.record_id, record.text, record.embedding, record.metadata)
    print("Total records:", len(store.list_records()))
