import re
def clean_text(text: str) -> str:
    # Remove extra spaces, fix line breaks, remove control chars
    text = re.sub(r'\s+', ' ', text)
    text = text.replace("  ", " ").strip()
    return text
