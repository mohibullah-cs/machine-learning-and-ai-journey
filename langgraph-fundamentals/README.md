LangGraph Fundamentals

A practical collection of Python examples covering the fundamental concepts of LangGraph, a framework for building stateful workflows and multi-step AI agents.

This repository explores graph architecture, state management, nodes, conditional execution, loops, and checkpointing through small, independent examples.

📚 Topics Covered

File| Concepts
"basic_state_graph.py"| StateGraph, nodes, START, and END
"multiple_nodes.py"| Sequential multi-node workflows
"conditional_routing.py"| Conditional edges and decision-based routing
"loops_and_retries.py"| Graph loops, retries, and termination conditions
"memory_checkpointing.py"| State persistence and MemorySaver

📁 Project Structure

LangGraph-Fundamentals/
├── basic_state_graph.py
├── multiple_nodes.py
├── conditional_routing.py
├── loops_and_retries.py
├── memory_checkpointing.py
└── README.md

⚙️ Installation

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Navigate to the folder

cd LangGraph-Fundamentals

3. Install dependencies

pip install langgraph

The first four examples work without an LLM API key.

▶️ Running Examples

Run any Python file independently:

python basic_state_graph.py

Or:

python conditional_routing.py

🧠 Core Concepts

State

Stores the information shared between graph nodes.

Nodes

Python functions that execute individual tasks and return state updates.

Edges

Define the execution path between nodes.

Conditional Routing

Allows workflows to select different execution paths based on conditions.

Loops and Retries

Enable repeated execution for iterative tasks and retry mechanisms.

Checkpointing

Saves graph state to support workflow continuation. This repository demonstrates in-memory checkpointing using "MemorySaver".

🎯 Learning Objectives

- Understand LangGraph architecture.
- Build and compile stateful graphs.
- Create reusable graph nodes.
- Implement conditional routing.
- Develop iterative workflows.
- Understand checkpointing and short-term memory.
- Build a foundation for multi-step AI agents.

🛠️ Technologies

- Python
- LangGraph
- LangChain Core
- TypedDict

📌 Purpose

This repository is part of my AI Engineering learning journey, focused on understanding graph-based workflows and the fundamentals of building stateful AI agents.

Author: Mohib Ullah
