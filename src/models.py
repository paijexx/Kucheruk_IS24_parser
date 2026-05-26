from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class CourtDecision(Base):
    __tablename__ = 'court_decisions'
    
    id = Column(Integer, primary_key=True)
    decision_id = Column(String(50))
    date = Column(String(50))
    case_number = Column(String(200))
    location = Column(String(100))
    judge = Column(String(100))
    text = Column(Text)