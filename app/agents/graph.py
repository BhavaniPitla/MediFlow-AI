from langgraph.graph import StateGraph, END
from app.agents.nodes import classify_task, run_tool, validate

def build_graph():
    graph = StateGraph(dict)
    graph.add_node("classify", classify_task)
    graph.add_node("tool", run_tool)
    graph.add_node("validate", validate)
    graph.set_entry_point("classify")
    graph.add_edge("classify", "tool")
    graph.add_edge("tool", "validate")
    graph.add_edge("validate", END)
    return graph.compile()