from html import escape

from fastapi import FastAPI, File, Form, Request, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app import extract, llm

app = FastAPI(title="Конспектирование файлов")
templates = Jinja2Templates(directory="app/templates")

ERRORS = {
    "Файл пустой.": "Загруженный файл пуст или не удалось распознать текст.",
    "Неподдерживаемый язык.": "Язык документа не поддерживается (только RU/EN).",
    "Ошибка чтения файла.": "Не удалось прочитать файл. Поддерживаются TXT, PDF, DOCX.",
}


def error_html(message: str) -> str:
    return f"""
    <div class="mt-6 bg-red-50 border-l-4 border-red-500 text-red-700 p-4 rounded-xl animate-fade-in">
        <strong class="font-bold">Ошибка:</strong> {escape(message)}<br>
        <span class="text-sm">Убедитесь, что файл не пустой, не повреждён и имеет формат TXT, PDF или DOCX (RU/EN).</span>
    </div>
    """


def summary_html(summary: dict) -> str:
    key_points_html = "".join(
        f"<li class='mb-2 flex items-start'><span class='text-blue-500 mr-2'>✔</span>"
        f"<span>{escape(str(point))}</span></li>"
        for point in summary.get("key_points", [])
    )

    return f"""
    <div class="bg-slate-50 border border-slate-200 rounded-xl p-6 shadow-sm animate-fade-in">
        <div id="summary-text" class="prose prose-slate max-w-none">
            <h3 class="text-2xl font-bold text-slate-800 mb-4">{escape(str(summary.get("title", "")))}</h3>
            <p class="text-slate-600 mb-6 leading-relaxed">{escape(str(summary.get("summary", "")))}</p>
            <h4 class="text-lg font-semibold text-slate-800 mb-3 border-b pb-2">Ключевые тезисы:</h4>
            <ul class="list-none pl-0">{key_points_html}</ul>
        </div>
        <button id="copy-btn" onclick="copyToClipboard()"
                class="mt-6 w-full bg-emerald-600 hover:bg-emerald-700 text-white font-bold py-2 px-4 rounded-lg transition-colors flex justify-center items-center gap-2">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                      d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"></path>
            </svg>
            Скопировать конспект
        </button>
    </div>
    """


def process_text(text: str) -> str:
    try:
        summary = llm.summarize(text)
    except Exception:
        return error_html("Не удалось получить конспект от нейросети: сервис недоступен или превышено время ожидания.")
    return summary_html(summary)


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/summaries", response_class=HTMLResponse)
async def add_summary(file: UploadFile = File(...)):
    data = await file.read()
    text = extract.extract_text(data, file.filename)

    if text in ERRORS:
        return error_html(ERRORS[text])

    return process_text(text)


@app.post("/api/summaries-text", response_class=HTMLResponse)
async def add_summary_text(text: str = Form(...)):
    text = text.strip()

    if len(text) < 50:
        return error_html("Текст слишком короткий: нужно хотя бы несколько предложений.")

    return process_text(text)


@app.get("/api/model-check")
def model_check():
    answer = llm.ask_model("Ответь одним словом: ты работаешь?")
    return {"model_answer": answer}