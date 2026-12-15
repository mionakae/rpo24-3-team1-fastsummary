import json
import httpx
 
 
def ask_model(prompt: str) -> str:
    response = httpx.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "qwen2.5:7b",
            "stream": False,
            "options": {
                "num_ctx": 16384,   # ~30–40 страниц текста
                "temperature": 0.2  
            },
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]

def summarize(text: str) -> dict:
    prompt = (
        "Ты — ассистент по конспектированию. Верни без пояснений:\n"
        '{"title": "...", "summary": "...", "key_points": ["...", "..."]}\n\n'
        f"Текст:\n{text}"
    )
    raw = ask_model(prompt)
    try:
        cleaned = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        data = json.loads(cleaned)
        return {
            "title": data.get("title", "Без названия"),
            "summary": data.get("summary", ""),
            "key_points": data.get("key_points", []),
        }
    except json.JSONDecodeError:
        return {"title": "Конспект", "summary": raw, "key_points": []}