import re
from src.models import CourtDecision

class DecisionParser:
    def __init__(self):
        self.patterns = {
            'decision_id': r"Решение №\s*(\S+)",
            'date': r"от\s+(\d{2}\.\d{2}\.\d{4})",
            'case_number': r"Дело №\s*(\S+)",
            'location': r"г\.\s*([А-Яа-я-]+)",
            'judge': r"Судья\s+([А-ЯЁ][а-яё]+\s+[А-ЯЁ]\.[А-ЯЁ]\.)"
        }

    def parse_text(self, text):
        res = CourtDecision(text=text)
        for key, pattern in self.patterns.items():
            match = re.search(pattern, text)
            if match:
                setattr(res, key, match.group(1))
        return res