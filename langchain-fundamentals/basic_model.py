"""Basic LangChain model invocation.
Install: pip install langchain-openai python-dotenv
.env: LLM_API_KEY, LLM_MODEL, LLM_BASE_URL
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
model = ChatOpenAI(
    model=os.getenv("LLM_MODEL", "openai/gpt-oss-120b"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"),
    temperature=0.2,
)
print(model.invoke("Explain LangChain in two sentences.").content)
