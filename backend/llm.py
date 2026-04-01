import requests

def ask_ollama(prompt: str, model: str = "qwen2.5:3b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )
    response.raise_for_status()
    return response.json()["response"]


if __name__ == "__main__":
    answer = ask_ollama("What is RRC Reconfiguration in 5G?")
    print(answer)