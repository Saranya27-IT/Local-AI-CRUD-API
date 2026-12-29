
from pydantic import BaseModel

class QAHistoryCreate(BaseModel):
    question: str
    answer: str

class QAHistoryUpdate(BaseModel):
    question: str
    answer: str
class AIAskRequest(BaseModel):
    question: str