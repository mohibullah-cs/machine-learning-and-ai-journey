"""Get structured output using a Pydantic schema.
Install: pip install langchain-core langchain-openai python-dotenv pydantic
"""
import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

class StudyPlan(BaseModel):
    topic: str = Field(description="The topic to study")
    duration_days: int = Field(description="Number of study days")
    tasks: list[str] = Field(description="Short daily tasks")

load_dotenv()
model = ChatOpenAI(
    model=os.getenv("LLM_MODEL", "openai/gpt-oss-120b"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1"),
)
result = model.with_structured_output(StudyPlan).invoke(
    "Make a 3-day beginner plan to learn prompt engineering."
)
print(result.model_dump())
