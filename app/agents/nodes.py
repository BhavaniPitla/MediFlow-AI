from app.services.medical_tools import search_medical_records, summarize_document, answer_medical_question, compare_lab_reports, extract_followup_instructions

def classify_task(state: dict):
    q = state["question"].lower()
    if "summar" in q:
        state["task"] = "summarize"
    elif "lab" in q or "compare" in q:
        state["task"] = "compare_lab"
    elif "follow" in q or "appointment" in q:
        state["task"] = "followup"
    elif "search" in q or "find" in q:
        state["task"] = "search"
    else:
        state["task"] = "answer"
    return state

def run_tool(state: dict):
    task = state["task"]
    q = state["question"]
    uid = state["user_id"]
    if task == "search":
        state["results"] = search_medical_records(q, uid)
        state["answer"] = "Found relevant records."
        state["sources"] = state["results"]
    elif task == "compare_lab":
        state["results"] = compare_lab_reports(uid)
        state["answer"] = "Lab comparison done. See documents."
        state["sources"] = []
    elif task == "followup":
        r = extract_followup_instructions(q, uid)
        state["answer"] = r["answer"]
        state["sources"] = r["sources"]
    elif task == "summarize":
        r = answer_medical_question(q, uid)
        state["answer"] = r["answer"]
        state["sources"] = r["sources"]
    else:
        r = answer_medical_question(q, uid)
        state["answer"] = r["answer"]
        state["sources"] = r["sources"]
    return state

def validate(state: dict):
    if not state.get("answer"):
        state["answer"] = "Not found in your records."
    return state