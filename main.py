import os
from src.parser import DecisionParser
from src.database import Database

def run():
    parser = DecisionParser()
    db = Database()
    folder = "parsed_decisions"
    
    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f"Положи файлы в папку {folder}")
        return

    for file in os.listdir(folder):
        with open(os.path.join(folder, file), 'r', encoding='utf-8') as f:
            content = f.read()
            data = parser.parse_text(content)
            db.save(data)
            print(f"Готово: {file}")

if __name__ == "__main__":
    run()