
from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager

from app.database import init_db
from app import crud
from app.schemas import QAHistoryCreate, QAHistoryUpdate, AIAskRequest
from app.ai_service import generate_answer


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Local AI CRUD API",
    description="A local AI-powered CRUD backend",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Local AI CRUD API!",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# CREATE
@app.post("/history")
def create_history(data: QAHistoryCreate):
    record_id = crud.create_record(data.question, data.answer)
    return {
        "message": "Record created successfully",
        "id": record_id
    }


# READ ALL
@app.get("/history")
def read_history():
    return crud.get_all_records()


# READ ONE
@app.get("/history/{record_id}")
def read_single_history(record_id: int):
    record = crud.get_record(record_id)

    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")

    return record


# UPDATE
@app.put("/history/{record_id}")
def update_history(record_id: int, data: QAHistoryUpdate):
    updated = crud.update_record(
        record_id,
        data.question,
        data.answer
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Record not found")

    return {"message": "Record updated successfully"}


# DELETE
@app.delete("/history/{record_id}")
def delete_history(record_id: int):
    deleted = crud.delete_record(record_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Record not found")

    return {"message": "Record deleted successfully"}

# AI ASK
@app.post("/ai/ask")
def ask_ai(data: AIAskRequest):

    try:
        answer = generate_answer(data.question)

        record_id = crud.create_record(
            data.question,
            answer
        )

        return {
            "message": "AI response generated successfully",
            "id": record_id,
            "question": data.question,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
