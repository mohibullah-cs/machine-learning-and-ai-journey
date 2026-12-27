LangChain Fundamentals

A hands-on collection of Python examples designed to explore the core concepts and practical capabilities of LangChain.

This repository focuses on understanding how to connect Large Language Models (LLMs), build reusable prompts, compose chains, process responses, and generate structured outputs.

📚 Topics Covered

File| Concepts
"basic_model.py"| Chat model initialization and invocation
"prompts_and_messages.py"| System messages, human messages, and prompt templates
"lcel_chain.py"| LangChain Expression Language (LCEL)
"batch_and_streaming.py"| Batch processing and streaming responses
"structured_output.py"| Structured responses using Pydantic

📁 Project Structure

LangChain-Fundamentals/
├── basic_model.py
├── prompts_and_messages.py
├── lcel_chain.py
├── batch_and_streaming.py
├── structured_output.py
└── README.md

⚙️ Installation

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Navigate to the folder

cd LangChain-Fundamentals

3. Install dependencies

pip install langchain langchain-core langchain-openai python-dotenv pydantic

🔑 Environment Configuration

Create a ".env" file in the project directory:

LLM_API_KEY=your_api_key
LLM_MODEL=openai/gpt-oss-120b
LLM_BASE_URL=https://api.groq.com/openai/v1

You can configure another OpenAI-compatible provider by changing the model and base URL.

Security: Never upload your actual API key or ".env" file to GitHub.

▶️ Running Examples

Run any example independently:

python basic_model.py

python lcel_chain.py

Each Python file demonstrates a separate LangChain concept.

🎯 Learning Objectives

- Understand LLM integration with LangChain.
- Work with reusable prompt templates.
- Build chains using LCEL.
- Understand batch execution and streaming.
- Generate structured outputs.
- Develop practical foundations for AI applications.

🛠️ Technologies

- Python
- LangChain
- LangChain Core
- LangChain OpenAI
- Pydantic
- Groq API (example provider)

📌 Purpose

This repository is part of my AI Engineering learning journey, focused on building practical knowledge of modern LLM frameworks through independent Python examples.

Author: Mohib Ullah
