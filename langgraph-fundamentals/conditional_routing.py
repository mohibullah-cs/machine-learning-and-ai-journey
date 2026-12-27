"""Route execution to different nodes based on state.
Install: pip install langgraph
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    question: str
    result: str

def route(state: State) -> Literal["python", "general"]:
    return "python" if "python" in state["question"].lower() else "general"

def python_helper(state: State):
    return {"result": "Sent to the Python helper."}

def general_helper(state: State):
    return {"result": "Sent to the general helper."}

builder = StateGraph(State)
builder.add_node("python", python_helper)
builder.add_node("general", general_helper)
builder.add_conditional_edges(
    START, route, {"python": "python", "general": "general"}
)
builder.add_edge("python", END)
builder.add_edge("general", END)
graph = builder.compile()
print(graph.invoke({"question": "How do Python loops work?", "result": ""}))
