import google.generativeai as genai
from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

def get_embedding(text: str):
    # Gemini Embedding API
    result = genai.embed_content(model="models/text-embedding-004", content=text)
    return result["embedding"]