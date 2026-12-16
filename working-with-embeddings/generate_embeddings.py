from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "I love programming.",
    "I enjoy writing code.",
    "Artificial intelligence is interesting.",
    "I like playing football."
]


# Generate embeddings
embeddings = model.encode(sentences)

print("Embedding Results:")

for sentence, embedding in zip(sentences, embeddings):
    print(f"\nText: {sentence}")
    print("Vector Dimensions:", len(embedding))


# Compare sentences
similarity_matrix = cosine_similarity(embeddings)

print("\n--- Similarity Scores ---")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = similarity_matrix[i][j]

        print(
            f"\n'{sentences[i]}'"
            f"\n'{sentences[j]}'"
            f"\nSimilarity: {score:.4f}"
        )


# Find the most similar pair
best_pair = None
highest_score = -1

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = similarity_matrix[i][j]

        if score > highest_score:
            highest_score = score
            best_pair = (sentences[i], sentences[j])


print("\n--- Most Similar Sentences ---")
print(best_pair[0])
print(best_pair[1])
print("Score:", round(highest_score, 4))
