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

        try:
            result = response.json()
        except ValueError:
            raise Exception("Invalid response received from Ollama.")

        answer = result.get("response")

        if not isinstance(answer, str) or not answer.strip():
            raise Exception("Ollama returned an empty or invalid answer.")

        return answer.strip()

    except requests.exceptions.ConnectionError:
        raise Exception(
            "Ollama is not running. Please start Ollama."
        )

    except requests.exceptions.Timeout:
        raise Exception(
            "AI response timed out. Please try again."
        )

    except requests.exceptions.RequestException:
        raise Exception(
            "Unable to communicate with Ollama API. Please try again."
        )
