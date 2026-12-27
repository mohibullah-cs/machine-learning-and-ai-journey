"""Run batch inputs and stream generated output.
Install: pip install langchain-core langchain-openai python-dotenv
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
model = ChatOpenAI(
    model=os.getenv("LLM_MODEL", "openai/gpt-oss-120b"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"),
)
chain = (
    ChatPromptTemplate.from_template("Define {term} in one sentence.")
    | model | StrOutputParser()
)
print("BATCH:")
for answer in chain.batch([
    {"term": "LLM"}, {"term": "RAG"}, {"term": "embeddings"}
]):
    print("-", answer)

print("\\nSTREAM:")
for chunk in chain.stream({"term": "vector database"}):
    print(chunk, end="", flush=True)
print()
