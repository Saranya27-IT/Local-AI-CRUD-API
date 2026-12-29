
import requests

OLLAMA_URL = "http://172.23.192.1:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


def generate_answer(question: str):
    payload = {
        "model": MODEL_NAME,
        "prompt": question,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except requests.exceptions.ConnectionError:
        raise Exception(
            "Ollama is not running. Please start Ollama."
        )

    except requests.exceptions.Timeout:
        raise Exception(
            "AI response timed out. Please try again."
        )

    except requests.exceptions.RequestException as error:
        raise Exception(f"Ollama API error: {error}")
