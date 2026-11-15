# ЗАГЛУШКА: вместо базы данных обычный список
_summaries = []

def save(summary: dict) -> dict:
    summary["id"] = len(_summaries) + 1
    _summaries.append(summary)
    return summary