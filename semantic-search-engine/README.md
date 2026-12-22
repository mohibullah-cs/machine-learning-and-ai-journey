# Semantic Search Engine

A Python-based semantic search engine that understands the meaning of user queries using text embeddings and vector similarity.

## Features

- Text embedding generation
- Semantic query understanding
- Cosine similarity calculation
- Document ranking
- Top-K search results
- Similarity score display

## Technologies

- Python
- Sentence Transformers
- NumPy
- all-MiniLM-L6-v2
- Cosine Similarity

## How It Works

1. Documents are converted into numerical embeddings.
2. The user enters a search query.
3. The query is converted into an embedding.
4. Cosine similarity compares query and document vectors.
5. Documents are ranked by similarity.
6. The top three matching results are displayed.

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Learning Outcomes

This project demonstrates practical knowledge of embeddings, vector representations, semantic similarity, information retrieval, and AI engineering fundamentals.
