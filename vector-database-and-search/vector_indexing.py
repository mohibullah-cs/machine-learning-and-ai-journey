"""A simple exact (flat) vector index using NumPy."""
import numpy as np

class FlatVectorIndex:
    def __init__(self):
        self.ids = []
        self.matrix = None

    def add(self, record_id: str, embedding):
        vector = np.asarray(embedding, dtype=np.float32)
        if vector.ndim != 1 or vector.size == 0:
            raise ValueError("Embedding must be a non-empty 1D vector.")
        if not np.isfinite(vector).all():
            raise ValueError("Embedding must contain finite values.")
        if self.matrix is not None and vector.size != self.matrix.shape[1]:
            raise ValueError("All vectors must have the same dimensions.")
        if record_id in self.ids:
            raise ValueError(f"Duplicate ID: {record_id}")
        self.matrix = vector[None, :] if self.matrix is None else np.vstack(
            [self.matrix, vector]
        )
        self.ids.append(record_id)

    def search(self, query, top_k=3):
        if self.matrix is None:
            return []
        query = np.asarray(query, dtype=np.float32)
        if query.ndim != 1 or query.size != self.matrix.shape[1]:
            raise ValueError("Query dimension does not match indexed vectors.")
        if top_k < 1:
            raise ValueError("top_k must be at least 1.")
        distances = np.linalg.norm(self.matrix - query, axis=1)
        order = np.argsort(distances)[:top_k]
        return [(self.ids[i], float(distances[i])) for i in order]

if __name__ == "__main__":
    index = FlatVectorIndex()
    index.add("doc-A", [0.1, 0.2, 0.3])
    index.add("doc-B", [0.8, 0.2, 0.1])
    index.add("doc-C", [0.2, 0.3, 0.4])
    print("Nearest vectors:", index.search([0.15, 0.25, 0.35], top_k=2))
