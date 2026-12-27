"""A basic LangGraph state graph.
Install: pip install langgraph
"""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    message: str

def greeting_node(state: State):
    return {"message": state["message"] + " Welcome to LangGraph!"}

builder = StateGraph(State)
builder.add_node("greeting", greeting_node)
builder.add_edge(START, "greeting")
builder.add_edge("greeting", END)
graph = builder.compile()
print(graph.invoke({"message": "Hello."}))
