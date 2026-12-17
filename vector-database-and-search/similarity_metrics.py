"""Common distance and similarity calculations for vectors."""
import numpy as np

def validate_vectors(a, b):
    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)
    if a.ndim != 1 or b.ndim != 1 or a.shape != b.shape:
        raise ValueError("Inputs must be 1D vectors with equal dimensions.")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        raise ValueError("Vectors must contain finite values.")
    return a, b

def cosine_similarity(a, b):
    a, b = validate_vectors(a, b)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        raise ValueError("Cosine similarity is undefined for a zero vector.")
    return float(np.dot(a, b) / denominator)

def euclidean_distance(a, b):
    a, b = validate_vectors(a, b)
    return float(np.linalg.norm(a - b))

def dot_product(a, b):
    a, b = validate_vectors(a, b)
    return float(np.dot(a, b))

if __name__ == "__main__":
    first = [0.2, 0.4, 0.6]
    second = [0.3, 0.5, 0.7]
    print("Cosine similarity:", round(cosine_similarity(first, second), 4))
    print("Euclidean distance:", round(euclidean_distance(first, second), 4))
    print("Dot product:", round(dot_product(first, second), 4))
