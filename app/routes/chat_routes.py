from fastapi import APIRouter, Depends, Form
from app.auth import get_current_user
from app.agents.medical_agent import run_agent
from app.database import save_chat, get_chat_history

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/")
def chat(question: str = Form(...), user=Depends(get_current_user)):
    answer = run_agent(question, user["id"])
    save_chat(user["id"], question, answer["answer"])
    return answer

@router.get("/history")
def history(user=Depends(get_current_user)):
    return {"history": get_chat_history(user["id"])}