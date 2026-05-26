from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import Base, DecisionModel

class Database:
    def __init__(self, db_url="sqlite:///decisions.db"):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def save(self, data):
        session = self.Session()
        new_entry = DecisionModel(
            decision_number=data.decision_id,
            decision_date=data.date,
            case_number=data.case_number,
            location=data.location,
            judge=data.judge,
            full_text=data.text
        )
        session.add(new_entry)
        session.commit()
        session.close()