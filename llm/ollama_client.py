import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama2"


def call_llm(prompt: str, timeout: int = 20) -> str | None:
    """
    Calls Ollama safely.
    Returns None if LLM times out or fails.
    """
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=timeout
        )
        response.raise_for_status()
        return response.json().get("response")

    except requests.Timeout:
        return None

    except requests.RequestException:
        return None
