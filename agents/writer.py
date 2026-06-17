from langchain_core.messages import SystemMessage

def writer_node(state, llm):
    messages = state["messages"]
    
    sys_msg = SystemMessage(content=(
        "You are an expert technical writer and analyst. "
        "Take the research provided in the conversation history and draft a "
        "clear, compelling, and structured investment memo in Markdown format. "
        "Include an executive summary, company profiles, and a final recommendation."
    ))
    
    # The last message from the researcher contains the compiled research
    response = llm.invoke([sys_msg] + messages[-1:])
    return {"messages": [response]}
