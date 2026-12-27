"""A sequential workflow with multiple nodes.
Install: pip install langgraph
"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class WorkflowState(TypedDict):
    topic: str
    notes: str
    final_answer: str

def research(state: WorkflowState):
    return {"notes": f"Key points collected about {state['topic']}."}

def summarize(state: WorkflowState):
    return {"final_answer": f"Summary: {state['notes']}"}

builder = StateGraph(WorkflowState)
builder.add_node("research", research)
builder.add_node("summarize", summarize)
builder.add_edge(START, "research")
builder.add_edge("research", "summarize")
builder.add_edge("summarize", END)
graph = builder.compile()
print(graph.invoke({
    "topic": "AI agents", "notes": "", "final_answer": ""
}))
