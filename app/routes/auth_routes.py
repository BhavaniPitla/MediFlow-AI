from fastapi import APIRouter, Request, Form
from fastapi.responses import JSONResponse
from app.database import create_user, get_user_by_email
from app.auth import hash_password, verify_password, create_token

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(name: str = Form(...), email: str = Form(...), password: str = Form(...)):
    if get_user_by_email(email):
        return JSONResponse({"error": "Email already exists"}, status_code=400)
    user_id = create_user(name, email, hash_password(password))
    return {"message": "Registered", "user_id": user_id}

@router.post("/login")
def login(email: str = Form(...), password: str = Form(...)):
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password_hash"]):
        return JSONResponse({"error": "Invalid email or password"}, status_code=401)
    token = create_token(user["id"], user["email"])
    return {"message": "Login success", "token": token, "user": {"id": user["id"], "name": user["name"], "email": user["email"]}}

@router.post("/logout")
def logout():
    return {"message": "Logged out. Please delete token on frontend."}