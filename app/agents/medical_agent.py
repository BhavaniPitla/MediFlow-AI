from app.agents.graph import build_graph
_graph = build_graph()

def run_agent(question: str, user_id: int):
    state = {"question": question, "user_id": user_id, "task": "", "answer": "", "sources": []}
    result = _graph.invoke(state)
    return {"answer": result["answer"], "sources": result.get("sources", []), "task": result.get("task")}