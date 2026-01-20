from pdfminer.high_level import extract_text
from docx import Document
import pandas as pd
import io

async def parse_file(file):
    data = await file.read()
    ext = file.filename.split(".")[-1].lower()

    if ext == "pdf":
        return extract_text(io.BytesIO(data)), "pdf"

    if ext == "docx":
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs), "docx"

    if ext == "csv":
        df = pd.read_csv(io.BytesIO(data))
        return df.to_csv(index=False), "csv"

    raise ValueError("Unsupported file")
