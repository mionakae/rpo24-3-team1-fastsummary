



# FastSummary

Сервис делает краткий конспект DOCX, PDF, TXT документов или вставленного текста на русском и английском языке. Для учеников, студентов и преподавателей.

## Команда

| Участник | Роль | GitHub |
|---|---|---|
| Юлбарсова Азиза | Капитан / руководитель проекта | @mionakae |
| Юлбарсова Азиза | Разработчик, тестировщик | @mionakae |
| Фамилия Имя | | @ник |
| Фамилия Имя | | @ник |

Группа (РПО-24/1, РПО-24/2, РПО-24/3 или КБ-24): РПО 24/3

## Что умеет сервис

- Принимает документы TXT, PDF, DOCX и текст, запускает обработку
- Возвращает структурированный результат
- Копирует готовый текст по одной кнопке

## Стек

| Часть | Что используем |
|---|---|
| Backend | Python 3.12+, FastAPI, Uvicorn|
| Frontend | Jinja2 + HTMX + Tailwind CSS (CDN)|
| Локальная модель |  Qwen2.5:7b через Ollama|
| База данных | Нету|
| Извлечение текста | PyMuPDF (PDF), python-docx (DOCX), Tesseract (OCR-фолбэк для сканов) |

## Как запустить

1. Установить Ollama и скачать модель: `ollama pull название-модели`
2. python -m venv venv  venv\Scripts\activate # Windows
3. pip install -r requirements.txt
4. uvicorn app.main:app --reloa

 
## Запуск
Установить Ollama и скачать модель: `ollama pull qwen2.5:7b`
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
 
Открыть: http://127.0.0.1:8000

## Модель
Нужна Ollama и модель qwen2.5:7b: ollama pull qwen2.5:7b

## Что пока заглушки
- extract.py: распознавание фото
- llm.py, parse_receipt: разбор чека моделью
- storage.py: база данных

## Структура репозитория

```
main.py/    маршруты, обработка ошибок
extract.py/ извлечение текста из TXT, PDF, DOCX
llm.py/     запрос к Ollama
frontend/   интерфейс
docs/       паспорт проекта, устав, требования, диаграммы
```


## Статус
Сервис готов: все ФТ (01–05) реализованы и проверены.
