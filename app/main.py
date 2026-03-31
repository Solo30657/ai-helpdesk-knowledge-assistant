from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import QuestionRequest, AnswerResponse
from .retrieval import find_best_document
from .generator import build_answer


app = FastAPI(
    title="AI Helpdesk Knowledge Assistant",
    version="1.0.0",
    description="Demo-mode retrieval-based assistant for common IT helpdesk questions."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "AI Helpdesk Knowledge Assistant API is running.",
        "mode": "demo",
        "endpoint": "/ask"
    }


@app.post("/ask", response_model=AnswerResponse)
def ask_question(payload: QuestionRequest):
    match = find_best_document(payload.question)
    result = build_answer(payload.question, match)
    return AnswerResponse(**result)
