import os, shutil
from fastapi import APIRouter, UploadFile, File, Depends
from fastapi.responses import JSONResponse
from app.auth import get_current_user
from app.database import save_document, get_documents_by_user, get_document_by_id, delete_document, update_document_status
from app.services.pdf_processor import extract_text_from_pdf
from app.services.text_cleaner import clean_text
from app.services.chunking import chunk_text
from app.services.embedding_service import get_embedding
from app.services.vector_store import add_chunks
from app.services.gemini_service import summarize_text

router = APIRouter(prefix="/documents", tags=["Documents"])
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload(file: UploadFile = File(...), user=Depends(get_current_user)):
    if not file.filename.lower().endswith(".pdf"):
        return JSONResponse({"error": "Only PDF allowed"}, status_code=400)
    path = os.path.join(UPLOAD_DIR, f"{user['id']}_{file.filename}")
    with open(path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    doc_id = save_document(user["id"], file.filename, path, "processing")
    try:
        pages = extract_text_from_pdf(path)
        full_text = "\n".join([p["text"] for p in pages])
        cleaned = clean_text(full_text)
        chunks = chunk_text(cleaned)
        # Embed + store
        for i, ch in enumerate(chunks):
            emb = get_embedding(ch)
            add_chunks(doc_id, user["id"], file.filename, i, ch, emb)
        summary = summarize_text(cleaned[:4000])
        update_document_status(doc_id, "completed", summary)
        return {"message": "Uploaded and processed", "document_id": doc_id, "summary": summary}
    except Exception as e:
        update_document_status(doc_id, "failed")
        return JSONResponse({"error": str(e)}, status_code=500)

@router.get("/")
def list_docs(user=Depends(get_current_user)):
    return {"documents": get_documents_by_user(user["id"])}

@router.get("/{doc_id}")
def get_doc(doc_id: int, user=Depends(get_current_user)):
    doc = get_document_by_id(doc_id, user["id"])
    if not doc:
        return JSONResponse({"error": "Not found"}, status_code=404)
    return doc

@router.delete("/{doc_id}")
def delete_doc(doc_id: int, user=Depends(get_current_user)):
    doc = get_document_by_id(doc_id, user["id"])
    if not doc:
        return JSONResponse({"error": "Not found"}, status_code=404)
    if os.path.exists(doc["file_path"]):
        os.remove(doc["file_path"])
    delete_document(doc_id, user["id"])
    return {"message": "Deleted"}