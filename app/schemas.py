from pydantic import BaseModel, Field


class QAHistoryCreate(BaseModel):
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)


class QAHistoryUpdate(BaseModel):
    question: str = Field(min_length=1)
    answer: str = Field(min_length=1)


class AIAskRequest(BaseModel):
    question: str = Field(min_length=1)
