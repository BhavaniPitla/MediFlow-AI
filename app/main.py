from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from app.routes import auth_routes, document_routes, chat_routes
from app.database import init_db

init_db()
app = FastAPI(title="MediFlow AI")

app.include_router(auth_routes.router)
app.include_router(document_routes.router)
app.include_router(chat_routes.router)

if os.path.exists("frontend"):
    app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def home():
    if os.path.exists("frontend/index.html"):
        return FileResponse("frontend/index.html")
    return {"message": "MediFlow AI is running"}