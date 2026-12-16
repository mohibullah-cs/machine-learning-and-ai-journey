import numpy as np


def calculate_euclidean_distance(vector_a, vector_b):
    return np.linalg.norm(vector_a - vector_b)


def calculate_cosine_similarity(vector_a, vector_b):
    dot_product = np.dot(vector_a, vector_b)

    magnitude_a = np.linalg.norm(vector_a)
    magnitude_b = np.linalg.norm(vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


# Example vectors
vectors = {
    "Vector A": np.array([1, 2, 3]),
    "Vector B": np.array([2, 3, 4]),
    "Vector C": np.array([5, 1, 2])
}

vector_a = vectors["Vector A"]

print("Vector Dimensions:", len(vector_a))

for name, vector in vectors.items():
    distance = calculate_euclidean_distance(vector_a, vector)
    similarity = calculate_cosine_similarity(vector_a, vector)

    print(f"\n{name}: {vector}")
    print("Euclidean Distance:", round(distance, 3))
    print("Cosine Similarity:", round(similarity, 3))
