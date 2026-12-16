import numpy as np
from sentence_transformers import SentenceTransformer

from documents import DOCUMENTS


MODEL_NAME = "all-MiniLM-L6-v2"
TOP_K = 3


class SemanticSearchEngine:

    def __init__(self):
        print("Loading embedding model...")

        self.model = SentenceTransformer(MODEL_NAME)

        self.documents = DOCUMENTS

        self.document_texts = [
            f"{doc['title']}. {doc['content']}"
            for doc in self.documents
        ]

        print("Generating document embeddings...")

        self.document_embeddings = self.model.encode(
            self.document_texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        print("Search engine is ready!")

    def generate_query_embedding(self, query):
        return self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )[0]

    def calculate_similarity(self, query_embedding):
        scores = np.dot(
            self.document_embeddings,
            query_embedding
        )

        return scores

    def search(self, query, top_k=TOP_K):

        if not query.strip():
            return []

        query_embedding = self.generate_query_embedding(query)

        similarity_scores = self.calculate_similarity(
            query_embedding
        )

        ranked_indices = np.argsort(
            similarity_scores
        )[::-1]

        results = []

        for index in ranked_indices[:top_k]:

            results.append({
                "title": self.documents[index]["title"],
                "content": self.documents[index]["content"],
                "category": self.documents[index]["category"],
                "score": float(similarity_scores[index])
            })

        return results

    def display_results(self, results):

        if not results:
            print("No search query provided.")
            return

        print("\n========== SEARCH RESULTS ==========")

        for rank, result in enumerate(results, start=1):

            print(f"\nResult #{rank}")
            print(f"Title: {result['title']}")
            print(f"Category: {result['category']}")
            print(f"Similarity: {result['score']:.4f}")
            print(f"Content: {result['content']}")

        print("\n====================================")


def main():

    engine = SemanticSearchEngine()

    print("\nSemantic Search Engine")
    print("Type 'exit' to close.")

    while True:

        query = input("\nEnter your search: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("Closing search engine...")
            break

        results = engine.search(query)

        engine.display_results(results)


if __name__ == "__main__":
    main()
