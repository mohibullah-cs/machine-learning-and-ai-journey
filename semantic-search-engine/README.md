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

## 📚Projects

1. Semantic Search Engine

An information retrieval project focused on understanding search queries and finding relevant content through semantic similarity rather than relying only on exact keyword matches.

Technologies: Python, NLP, Semantic Search, Vector Similarity.

2. MAEVON — AI Knowledge & Research Assistant

An AI-powered knowledge platform that combines document processing, semantic search, Retrieval-Augmented Generation (RAG) and AI conversations to deliver research insights with source citations.

Technologies: Python, Flask, SQLite, NumPy, JavaScript, Groq API.

- 🌐 Live Demo: https://maevon.onrender.com
- 💻 GitHub: https://github.com/mohibullah-cs/MAEVON

Building practical AI solutions through continuous learning and experimentation.
