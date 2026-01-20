from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import uuid

from document_parser import parse_file
from embeddings import embed_text, embed_query
from qdrant_utils import init_qdrant, upsert_chunks, search_chunks
from rag import generate_answer

load_dotenv()

app = FastAPI(title="RAG Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/chat/upload")
async def upload(file: UploadFile = File(...)):
    content, file_type = await parse_file(file)
    chunks = [content[i:i+1000] for i in range(0, len(content), 850)]

    init_qdrant(len(embed_text("test")))

    for chunk in chunks:
        upsert_chunks(chunk, file_type)

    return "File indexed successfully."

@app.post("/chat")
async def chat(payload: dict):
    question = payload.get("message")
    query_vec = embed_query(question)
    results = search_chunks(query_vec)

    answer = generate_answer(question, results)
    return {"reply": answer}
