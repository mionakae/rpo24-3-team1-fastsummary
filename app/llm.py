
import httpx
 
 
def ask_model(prompt: str) -> str:
    response = httpx.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen2.5:7b",
            "stream": False,
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]

def summarize(text: str) -> dict:
    # ЗАГЛУШКА: потом здесь будет запрос к модели
    return {
        "title": "Конспект документа",
        "summary": "Краткое содержание: документ описывает...",
        "key_points": ["пункт 1", "пункт 2", "пункт 3"],
    }
    