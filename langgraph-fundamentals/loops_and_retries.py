"""A graph loop with a termination condition.
Install: pip install langgraph
"""
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    attempts: int
    status: str

def attempt(state: State):
    count = state["attempts"] + 1
    status = "complete" if count >= 3 else "retry"
    print(f"Attempt {count}: {status}")
    return {"attempts": count, "status": status}

def decide(state: State) -> Literal["again", "finish"]:
    return "finish" if state["status"] == "complete" else "again"

builder = StateGraph(State)
builder.add_node("attempt", attempt)
builder.add_edge(START, "attempt")
builder.add_conditional_edges(
    "attempt", decide, {"again": "attempt", "finish": END}
)
graph = builder.compile()
print(graph.invoke({"attempts": 0, "status": "retry"}))
