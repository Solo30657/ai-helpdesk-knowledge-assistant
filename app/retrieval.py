from pathlib import Path
import re
from .demo_data import DOCUMENT_METADATA


DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def tokenize(text: str) -> list[str]:
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return [tok for tok in cleaned.split() if tok]


def load_documents() -> dict:
    documents = {}
    for filename, meta in DOCUMENT_METADATA.items():
        path = DOCS_DIR / filename
        if path.exists():
            documents[filename] = {
                "title": meta["title"],
                "keywords": meta["keywords"],
                "content": path.read_text(encoding="utf-8")
            }
    return documents


def score_document(question: str, doc: dict) -> int:
    q_norm = normalize(question)
    q_tokens = set(tokenize(question))
    score = 0

    for keyword in doc["keywords"]:
        keyword_norm = keyword.lower()
        if " " in keyword_norm:
            if keyword_norm in q_norm:
                score += 3
        else:
            if keyword_norm in q_tokens:
                score += 2

    for line in doc["content"].splitlines():
        line_norm = normalize(line)
        if any(tok in line_norm for tok in list(q_tokens)[:8]):
            score += 1

    return score


def confidence_from_score(score: int) -> str:
    if score >= 8:
        return "High"
    if score >= 4:
        return "Medium"
    return "Low"


def find_best_document(question: str) -> dict:
    documents = load_documents()
    best = None
    best_score = -1

    for filename, doc in documents.items():
        score = score_document(question, doc)
        if score > best_score:
            best_score = score
            best = {
                "filename": filename,
                "title": doc["title"],
                "content": doc["content"],
                "score": score,
                "confidence": confidence_from_score(score)
            }

    return best or {}
