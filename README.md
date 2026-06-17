# Autonomous AI Agents 🧠

A CLI-based framework for orchestrating multiple specialized AI agents using LangGraph.

## Features
- **LangGraph Routing**: Implements `StateGraph` for highly deterministic, cyclic agent workflows.
- **Specialized Personas**: Includes a `Researcher` agent capable of using tools and a `Writer` agent for report synthesis.
- **Dynamic Tool Use**: Agents can autonomously trigger Python functions when they lack knowledge.

## How to Run
```bash
pip install -r requirements.txt
python main.py
```
