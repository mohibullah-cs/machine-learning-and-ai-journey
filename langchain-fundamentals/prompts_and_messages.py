"""Prompt templates and message roles.
Install: pip install langchain-core langchain-openai python-dotenv
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()
model = ChatOpenAI(
    model=os.getenv("LLM_MODEL", "openai/gpt-oss-120b"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"),
)
messages = [
    SystemMessage(content="You are a patient Python tutor."),
    HumanMessage(content="Explain a Python function simply."),
]
print("Messages:", model.invoke(messages).content)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {subject} teacher."),
    ("human", "Explain {topic} for a beginner."),
])
print("Template:", (prompt | model).invoke({
    "subject": "Python", "topic": "list comprehensions"
}).content)
