"""Compose prompt -> model -> output parser with LCEL.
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
prompt = ChatPromptTemplate.from_template(
    "Give three practical tips for learning {topic}."
)
chain = prompt | model | StrOutputParser()
print(chain.invoke({"topic": "AI engineering"}))
