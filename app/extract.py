import fitz  # PyMuPDF
import docx
import io
import re

def extract_text(data: bytes, filename: str) -> str:
    text = ""
    ext = filename.split('.')[-1].lower()

    try:
        if ext == 'txt':
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                text = data.decode("cp1251", errors="ignore")
        elif ext == 'pdf':
            pdf_document = fitz.open(stream=data, filetype="pdf")
            for page in pdf_document:
                text += page.get_text() + "\n"
        elif ext in ['doc', 'docx']:
            doc = docx.Document(io.BytesIO(data))
            for para in doc.paragraphs:
                text += para.text + "\n"
    except Exception as e:
        return "Ошибка чтения файла."

    text = text.strip()
    if not text or len(text) < 50: # Проверка на пустоту 
        return "Файл пустой."
    
    # Проверка языка 
    # Если нет ни кириллицы, ни латиницы - значит язык не поддерживается
    ru_chars = len(re.findall(r'[а-яА-Я]', text))
    en_chars = len(re.findall(r'[a-zA-Z]', text))
    if ru_chars < 10 and en_chars < 10:
        return "Неподдерживаемый язык."

    return text[:50000] 