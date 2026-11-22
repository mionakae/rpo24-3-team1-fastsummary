def extract_text(data: bytes) -> str:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        text = data.decode("cp1251", errors="ignore")

    text = text.strip()
    if not text:
        return "Файл пустой."
    return text[:12000]

#извлечение из загруженного txt файла