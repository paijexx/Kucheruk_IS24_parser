import re
from src.models import CourtDecision 

class DecisionParser:
    def __init__(self):
        # Паттерны для поиска данных о коллекционных монетах
        self.patterns = {
            'decision_id': r"Лот №\s*(\d+)",
            'date': r"Дата аукциона:\s*(\d{2}\.\d{2}\.\d{4})",
            'case_number': r"Наименование:\s*(.+)",
            'location': r"Город:\s*([А-Яа-я-]+)",
            'judge': r"Эксперт:\s*(.+)"
        }

    def parse_text(self, text):
        # Мы оставляем CourtDecision, чтобы не менять модели, 
        # просто записываем в них данные о монетах
        res = CourtDecision(text=text)
        for key, pattern in self.patterns.items():
            match = re.search(pattern, text)
            if match:
                # .strip() убирает лишние пробелы и символы переноса строки
                setattr(res, key, match.group(1).strip())
        return res