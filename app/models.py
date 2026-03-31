from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=3, description="User support question")


class AnswerResponse(BaseModel):
    answer: str
    source: str
    confidence: str
    suggested_next_step: str
