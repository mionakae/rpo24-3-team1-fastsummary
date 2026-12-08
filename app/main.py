from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
 
from app import extract, llm, storage
 
app = FastAPI(title="Конспектирование файлов")
 
@app.get("/", response_class=HTMLResponse)
def index():
    with open("app/templates/index.html", encoding="utf-8") as f:
        return f.read()
 
@app.post("/api/summaries", response_class=HTMLResponse)
async def add_summary(file: UploadFile = File(...)):
    data = await file.read()
    text = extract.extract_text(data)

    # Состояние: Ошибка (ФТ-02)
    if text == "Файл пустой.":
        return """
        <div class="error-box">
            <strong>Ошибка:</strong> Загруженный файл пуст или не удалось распознать текст.<br>
            Убедитесь, что файл не пустой и имеет кодировку UTF-8 или Windows-1251.
        </div>
        <p style="margin-top: 10px; color: #666;">Попробуйте загрузить другой файл.</p>
        """
    
    summary = llm.summarize(text)
    saved = storage.save(summary)

    #списки тезисов для красивого вывода
    key_points_html = "".join([f"<li>{point}</li>" for point in saved['key_points']])
    
    return f"""
    <div class="summary-box">
        <div id="summary-text">
            <h3>{saved['title']}</h3>
            <p>{saved['summary']}</p>
            <h4>Ключевые тезисы:</h4>
            <ul>{key_points_html}</ul>
        </div>
        <button class="btn-copy" id="copy-btn" onclick="copyToClipboard()">Скопировать текст</button>
    </div>
    """

@app.get("/api/model-check")
def model_check():
    answer = llm.ask_model("Ответь одним словом: ты работаешь?")
    return {"model_answer": answer}