import fitz  # PyMuPDF
import docx
import io
import re

def _decode_txt(data: bytes) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("cp1251", errors="ignore")

def _ocr_pdf(pdf_document) -> str: #для сканов
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        return ""
    parts = []
    for page in pdf_document:
        pix = page.get_pixmap(dpi=200)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        parts.append(pytesseract.image_to_string(img, lang="rus+eng"))
    return "\n".join(parts)

def extract_text(data: bytes, filename: str) -> str:
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    text = ""

    try:
        if ext == "txt":
            text = _decode_txt(data)

        elif ext == "pdf":
            pdf_document = fitz.open(stream=data, filetype="pdf")
            text = "\n".join(page.get_text() for page in pdf_document)
            # Если текстовый слой пустой — пробуем OCR
            if len(text.strip()) < 50:
                text = _ocr_pdf(pdf_document)

        elif ext == "docx":
            doc = docx.Document(io.BytesIO(data))
            text = "\n".join(para.text for para in doc.paragraphs)

        elif ext == "doc":
            # Старый .doc python-docx не читает. Честно возвращаем ошибку.
            return "Ошибка чтения файла."

        else:
            return "Ошибка чтения файла."

    except Exception:
        return "Ошибка чтения файла."

    text = text.strip()

    if len(text) < 50:
        return "Файл пустой."

    ru_chars = len(re.findall(r"[а-яА-ЯёЁ]", text))
    en_chars = len(re.findall(r"[a-zA-Z]", text))
    if ru_chars + en_chars < 10:
        return "Неподдерживаемый язык."

    # 60 000 символов — ориентир под 30 страниц.
    return text[:60000]
    