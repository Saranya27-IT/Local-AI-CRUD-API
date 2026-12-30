# Local AI-Powered CRUD API

A locally hosted AI-powered REST API built using **FastAPI, SQLite, Ollama, and Llama 3.2:1b**. The application supports CRUD operations, generates AI responses locally, and stores question-answer history in an SQLite database.

## Project Overview

This project combines traditional REST API development with local Large Language Model (LLM) integration.

Users can:
- Create, retrieve, update, and delete question-answer records.
- Ask questions and receive AI-generated responses.
- Store AI-generated responses automatically in SQLite.
- Access API endpoints through interactive Swagger documentation.

## Architecture
```text
             User / Client
                   |
                   v
             FastAPI Backend
                   |
          +--------+--------+
          |                 |
          v                 v
      SQLite DB        AI Service
          |                 |
          |                 v
          |             Ollama API
          |                 |
          |                 v
          |            Llama 3.2:1b
          |                 |
          +--------<--------+
                   |
                   v
             JSON Response
```

## API Documentation

The FastAPI Swagger UI provides interactive API documentation
for testing all available endpoints.

![FastAPI Swagger UI](swagger-ui-image.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLite | Database storage |
| Ollama | Local AI model execution |
| Llama 3.2:1b | AI response generation |
| Uvicorn | ASGI server |
| Ubuntu on WSL2 | Linux deployment environment |
| systemd | Background service management |

## Features

### 1. CRUD Operations
- Create records
- Retrieve all records
- Retrieve a record by ID
- Update existing records
- Delete records

### 2. Local AI Integration
- Connects FastAPI with Ollama.
- Uses the Llama 3.2:1b model.
- Generates answers locally through the Ollama API.
- Saves generated question-answer pairs in SQLite.

### 3. Database Management
- Stores questions and answers.
- Maintains record IDs and creation timestamps.
- Preserves previous records.

### 4. Linux Deployment
- Runs on Ubuntu through WSL2.
- Uses systemd to manage the FastAPI application.
- Supports automatic service startup when the WSL environment starts.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/history` | Create a history record |
| GET | `/history` | Retrieve all records |
| GET | `/history/{record_id}` | Retrieve a record |
| PUT | `/history/{record_id}` | Update a record |
| DELETE | `/history/{record_id}` | Delete a record |
| POST | `/ai/ask` | Generate an AI response |

## Project Structure

```text
Local-AI-CRUD-API/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   ├── crud.py
│   ├── ai_service.py
│   └── init.py
│
├── venv/
├── database.db
└── requirements.txt
```

## Installation and Setup

### Prerequisites
- Python
- FastAPI
- Ollama
- Ubuntu on WSL2
- Llama 3.2:1b model

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Local-AI-CRUD-API
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the AI model

```bash
ollama pull llama3.2:1b
```

Ensure Ollama is running and accessible from the Ubuntu environment.

### 5. Configure the Ollama API URL

In `app/ai_service.py`, configure `OLLAMA_URL` to point to the Ollama API reachable from WSL2:

```python
OLLAMA_URL = "http://<WINDOWS_HOST_IP>:11434/api/generate"
```

Replace the placeholder with the reachable Windows host IP.

### 6. Run the application manually

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 7. Access Swagger documentation

Open:

http://localhost:8000/docs

## Testing the AI Endpoint

Endpoint:

`POST /ai/ask`

Request body:

```json
{
  "question": "Explain Python in simple words for a beginner."
}
```

Expected response structure:

```json
{
  "message": "AI response generated successfully",
  "id": 4,
  "question": "Explain Python in simple words for a beginner.",
  "answer": "AI-generated response..."
}
```

The response ID identifies the saved history record.

## systemd Deployment

The application is configured as a Linux systemd service.

Service file:

`/etc/systemd/system/local-ai-api.service`

### Service commands

Start:

```bash
sudo systemctl start local-ai-api
```

Stop:

```bash
sudo systemctl stop local-ai-api
```

Restart:

```bash
sudo systemctl restart local-ai-api
```

Check status:

```bash
sudo systemctl status local-ai-api
```

Enable automatic startup:

```bash
sudo systemctl enable local-ai-api
```

View logs:

```bash
sudo journalctl -u local-ai-api -f
```

## Testing and Verification

The following tests were successfully performed:

- FastAPI application startup.
- Health endpoint returning `200 OK`.
- SQLite history retrieval.
- CRUD endpoint verification.
- Windows Ollama connectivity from WSL2.
- Llama 3.2:1b response generation.
- AI response storage in SQLite.
- systemd service startup.
- Automatic service startup after WSL shutdown and reopening.
- Automated API testing using Pytest.
- Input validation testing for empty questions and answers.
- AI error-handling testing for unavailable Ollama service.

### Run Automated Tests

```bash
python -m pytest -v
```
**Test Results:** 10 tests passed successfully.

## Future Enhancements

- Add API authentication and authorization.
- Implement advanced error handling and centralized logging.
- Add rate limiting and enhanced input validation.
- Build a user-friendly frontend interface.
- Support additional locally hosted AI models.
- Improve API performance and scalability.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building REST APIs using FastAPI.
- Implementing CRUD operations.
- Working with SQLite databases.
- Integrating locally hosted LLMs.
- Connecting Windows-hosted services with WSL2.
- Deploying and managing Linux background services using systemd.

## Author

**Saranya Ramesh**

Third-Year Information Technology Student

Interests: Python Development, Backend Development, and Artificial Intelligence.
