import sqlite3
import pytest

from fastapi.testclient import TestClient
from app.main import app
from app import database, crud


@pytest.fixture
def client(tmp_path, monkeypatch):

    test_db = tmp_path / "test_database.db"

    def get_test_connection():
        connection = sqlite3.connect(test_db)
        connection.row_factory = sqlite3.Row
        return connection

    monkeypatch.setattr(database, "get_connection", get_test_connection)
    monkeypatch.setattr(crud, "get_connection", get_test_connection)

    database.init_db()

    return TestClient(app)


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running successfully"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_history(client):
    response = client.post(
        "/history",
        json={
            "question": "What is Python?",
            "answer": "Python is a programming language."
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Record created successfully"


def test_read_history(client):
    client.post(
        "/history",
        json={
            "question": "What is FastAPI?",
            "answer": "FastAPI is a Python web framework."
        }
    )

    response = client.get("/history")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_history(client):
    create_response = client.post(
        "/history",
        json={
            "question": "Old question",
            "answer": "Old answer"
        }
    )

    record_id = create_response.json()["id"]

    response = client.put(
        f"/history/{record_id}",
        json={
            "question": "Updated question",
            "answer": "Updated answer"
        }
    )

    assert response.status_code == 200


def test_delete_history(client):
    create_response = client.post(
        "/history",
        json={
            "question": "Delete this",
            "answer": "Temporary record"
        }
    )

    record_id = create_response.json()["id"]

    response = client.delete(f"/history/{record_id}")

    assert response.status_code == 200


def test_read_missing_record(client):
    response = client.get("/history/999")

    assert response.status_code == 404
def test_create_history_empty_question(client):
    response = client.post(
        "/history",
        json={
            "question": "",
            "answer": "Python is a programming language."
        }
    )

    assert response.status_code == 422


def test_create_history_empty_answer(client):
    response = client.post(
        "/history",
        json={
            "question": "What is Python?",
            "answer": ""
        }
    )

    assert response.status_code == 422
def test_ai_ask_ollama_unavailable(client, monkeypatch):
    from app import main

    def mock_generate_answer(question):
        raise Exception("Ollama is not running. Please start Ollama.")

    monkeypatch.setattr(main, "generate_answer", mock_generate_answer)

    response = client.post(
        "/ai/ask",
        json={"question": "What is Python?"}
    )

    assert response.status_code == 503
    assert response.json()["detail"] == (
        "Ollama is not running. Please start Ollama."
    )
