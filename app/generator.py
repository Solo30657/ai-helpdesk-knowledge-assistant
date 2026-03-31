import re
from .demo_data import FALLBACK_RESPONSE


def extract_steps(content: str) -> list[str]:
    steps = []
    for line in content.splitlines():
        line = line.strip()
        if not line:
            continue
        if re.match(r"^([0-9]+\.|-)", line):
            cleaned = re.sub(r"^([0-9]+\.|-)\s*", "", line)
            steps.append(cleaned)
    return steps[:3]


def extract_next_step(content: str) -> str:
    for line in content.splitlines():
        if line.lower().startswith("escalation:"):
            return line.split(":", 1)[1].strip()
    return "Contact the helpdesk if the issue continues after completing the documented steps."


def build_answer(question: str, match: dict) -> dict:
    if not match or match.get("confidence") == "Low":
        return FALLBACK_RESPONSE

    steps = extract_steps(match["content"])
    next_step = extract_next_step(match["content"])

    if steps:
        answer = " ".join([f"{idx + 1}. {step}" for idx, step in enumerate(steps)])
    else:
        first_lines = [line.strip() for line in match["content"].splitlines() if line.strip()]
        answer = " ".join(first_lines[:2]) if first_lines else FALLBACK_RESPONSE["answer"]

    return {
        "answer": answer,
        "source": match["title"],
        "confidence": match["confidence"],
        "suggested_next_step": next_step,
    }
