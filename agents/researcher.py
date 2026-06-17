from langchain_core.messages import SystemMessage

def researcher_node(state, llm):
    messages = state["messages"]
    
    # Check if we need to set the system prompt
    if len(messages) == 1:
        sys_msg = SystemMessage(content=(
            "You are a world-class researcher. Your goal is to gather information "
            "using the search_web tool to answer the user's initial request. "
            "Once you have gathered enough information to fully answer the request, "
            "synthesize it and provide a comprehensive final research summary. "
            "DO NOT write the final report, just output the raw research data."
        ))
        messages = [sys_msg] + messages

    response = llm.invoke(messages)
    return {"messages": [response]}
