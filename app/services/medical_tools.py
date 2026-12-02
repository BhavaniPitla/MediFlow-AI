from app.services.embedding_service import get_embedding
from app.services.vector_store import search_chunks
from app.services.gemini_service import answer_with_context, summarize_text
from app.database import get_documents_by_user

def search_medical_records(query: str, user_id: int):
    emb = get_embedding(query)
    results = search_chunks(emb, user_id)
    return results

def summarize_document(text: str):
    return summarize_text(text)

def answer_medical_question(question: str, user_id: int):
    results = search_medical_records(question, user_id)
    if not results:
        return {"answer": "Not found in your records.", "sources": []}
    context = "\n".join([r["text"] for r in results])
    ans = answer_with_context(question, context)
    return {"answer": ans, "sources": results}

def compare_lab_reports(user_id: int):
    docs = get_documents_by_user(user_id)
    return {"message": "Compare matching test names, values, dates across your reports. No diagnosis.", "documents": docs}

def extract_followup_instructions(question: str, user_id: int):
    res = answer_medical_question("Extract follow-up dates, appointments, tests and instructions: " + question, user_id)
    return res