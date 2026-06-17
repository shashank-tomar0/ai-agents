from langchain_core.tools import tool

@tool
def search_web(query: str) -> str:
    """
    Searches the web for information about the query.
    Call this tool when you need to research up-to-date information.
    """
    print(f"[Tool: Search] Triggered for query: '{query}'")
    
    if "battery" in query.lower() or "solid state" in query.lower():
        return (
            "Solid-state batteries (SSBs) replace the liquid or polymer gel electrolyte "
            "found in current lithium-ion batteries with a solid electrolyte. "
            "Top companies working on this include: "
            "1. QuantumScape: Backed by VW, focusing on anode-less lithium-metal batteries. "
            "2. Solid Power: Partnered with Ford and BMW, focusing on sulfide-based solid electrolytes. "
            "3. Toyota: Holds the most patents in the space, planning to launch SSB vehicles by 2027. "
            "They promise higher energy density, faster charging, and increased safety."
        )
    return "No relevant search results found. Try a different query."
