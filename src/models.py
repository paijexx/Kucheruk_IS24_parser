from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from dataclasses import dataclass

Base = declarative_base()

@dataclass
class CourtDecision:
    decision_id: str = "Не указан"
    date: str = "Не указана"
    case_number: str = "Не указан"
    location: str = "Не указано"
    judge: str = "Не указан"
    text: str = ""

class DecisionModel(Base):
    __tablename__ = 'decisions'
    id = Column(Integer, primary_key=True, autoincrement=True)
    decision_number = Column(String)
    decision_date = Column(String)
    case_number = Column(String)
    location = Column(String)
    judge = Column(String)
    full_text = Column(Text)