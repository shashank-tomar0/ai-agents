from typing import List, Dict, Any

class Orchestrator:
    def __init__(self):
        print("Initializing Autonomous Multi-Agent Framework...")
        # In a real app, initialize LangGraph state, LLM clients, and vector DB here
        self.state = {}

    def decompose_task(self, goal: str) -> List[Dict[str, Any]]:
        print(f"Orchestrator decomposing goal: {goal}")
import os
from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

from agents.researcher import researcher_node
from agents.writer import writer_node
from tools.search_tool import search_web
from dotenv import load_dotenv

load_dotenv()

# 1. Define State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]

# 2. Define Routing Logic
def should_continue(state):
    messages = state["messages"]
    last_message = messages[-1]
    
    # If the researcher made a tool call, route to tools
    if last_message.tool_calls:
        print("Routing -> TOOLS")
        return "tools"
    
    # If the researcher is done (no tool calls), route to writer
    print("Routing -> WRITER")
    return "writer"

def main():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("ERROR: GROQ_API_KEY environment variable not set. Please set it in a .env file or environment.")
        return

    print("Initializing Autonomous Multi-Agent Framework...")
    
    # Initialize LLM and bind tools
    llm = ChatGroq(api_key=api_key, model="llama3-70b-8192", temperature=0)
    tools = [search_web]
    llm_with_tools = llm.bind_tools(tools)
    
    # Create workflow
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("researcher", lambda state: researcher_node(state, llm_with_tools))
    workflow.add_node("tools", ToolNode(tools))
    workflow.add_node("writer", lambda state: writer_node(state, llm))
    
    # Define edges
    workflow.set_entry_point("researcher")
    
    # Conditional edge from researcher
    workflow.add_conditional_edges(
        "researcher",
        should_continue,
        {
            "tools": "tools",
            "writer": "writer"
        }
    )
    
    # Always return from tools back to researcher to evaluate findings
    workflow.add_edge("tools", "researcher")
    
    # After writer, we are done
    workflow.add_edge("writer", END)
    
    # Compile
    app = workflow.compile()
    
    # Execute
    goal = "Research the latest solid-state battery tech and summarize the top 3 companies."
    print(f"\n[USER GOAL]: {goal}\n")
    print("="*60)
    
    inputs = {"messages": [HumanMessage(content=goal)]}
    
    for output in app.stream(inputs, {"recursion_limit": 10}):
        for key, value in output.items():
            print(f"\n[{key.upper()} Output]:")
            if "messages" in value and value["messages"]:
                content = value["messages"][-1].content
                print(content if content else "(Tool Invocation Sent...)")
            print("-" * 60)

if __name__ == "__main__":
    main()
