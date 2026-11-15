from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
 
from app import extract, llm, storage
 
app = FastAPI(title="Конспектирование файлов")
 
 
@app.get("/", response_class=HTMLResponse)
def index():
    with open("app/templates/index.html", encoding="utf-8") as f:
        return f.read()
 
 
@app.post("/api/summaries")
async def add_summary(file: UploadFile = File(...)):
    data = await file.read()
    text = extract.extract_text(data)
    summary = llm.summarize(text)
    return storage.save(summary)

@app.get("/api/model-check")
def model_check():
    answer = llm.ask_model("Ответь одним словом: ты работаешь?")
    return {"model_answer": answer}