from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import Base

class Database:
    def __init__(self, db_url='sqlite:///decisions.db'):
        self.engine = create_engine(db_url)
        
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def save_decision(self, decision):
        session = self.Session()
        try:
            # Принудительно связываем объект с сессией
            session.add(decision)
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Ошибка при сохранении: {e}")
        finally:
            session.close()