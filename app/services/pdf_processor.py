from pypdf import PdfReader

def extract_text_from_pdf(path: str):
    reader = PdfReader(path)
    pages = []
    for i, page in enumerate(reader.pages):
        txt = page.extract_text() or ""
        pages.append({"page": i + 1, "text": txt})
    return pages