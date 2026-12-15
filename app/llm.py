
import json
import os
import re
import httpx

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434") #вынесла адрес llm сервиса в переменную ок

def ask_model(prompt: str) -> str:
    response = httpx.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": "qwen2.5:7b",
            "stream": False,
            "options": {
                "num_ctx": 32768,
                "temperature": 0.2,
                "num_predict": 1200,
            },
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=180,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def _parse_json(raw: str) -> dict: #функция для очистки json файла, парсер ответа модели
    cleaned = raw.strip() #от пробелов и лишних переносов
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned) #убирает символы-обертку json файла ок...
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", cleaned, re.S)
        if match:
            return json.loads(match.group(0))
        raise

def summarize(text: str) -> dict:
    prompt = (
        "Ты — ассистент по конспектированию. Определи язык исходного текста.\n"
        "Все поля JSON верни на том же языке, что и исходный текст. Не переводи.\n"
        "Верни только JSON без markdown и пояснений:\n"
        '{"title": "...", "summary": "...", "key_points": ["...", "..."]}\n\n'
        f"Текст:\n{text}"
    ) #уточнила промпт ок

    raw = ask_model(prompt)

    try:
        data = _parse_json(raw)
        return {
            "title": data.get("title", "Без названия"),
            "summary": data.get("summary", ""),
            "key_points": data.get("key_points", []),
        }
    except Exception:
        return {"title": "Конспект", "summary": raw, "key_points": []}




