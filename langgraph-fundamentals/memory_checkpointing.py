"""Short-term state using an in-memory checkpointer.
Install: pip install langgraph
Note: MemorySaver data is lost when the process stops.
"""
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import MemorySaver

def respond(state: MessagesState):
    latest = state["messages"][-1]
    return {"messages": [("assistant", f"I received: {latest.content}")]}

builder = StateGraph(MessagesState)
builder.add_node("respond", respond)
builder.add_edge(START, "respond")
builder.add_edge("respond", END)

graph = builder.compile(checkpointer=MemorySaver())
config = {"configurable": {"thread_id": "demo-session"}}
first = graph.invoke({"messages": [("user", "Hello")]}, config)
print(first["messages"][-1].content)
second = graph.invoke({"messages": [("user", "What did I just send?")]}, config)
print(second["messages"][-1].content)
