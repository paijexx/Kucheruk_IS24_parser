import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

try:
    from src.parser import DecisionParser
    from src.database import Database
except ImportError:
    from parser import DecisionParser
    from database import Database

def main():
    input_folder = 'parsed_decisions'
    
    if not os.path.exists(input_folder):
        return

    parser = DecisionParser()
    db = Database()

    files = [f for f in os.listdir(input_folder) if f.endswith('.txt')]
    
    if not files:
        return

    for filename in files:
        file_path = os.path.join(input_folder, filename)
        
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
            
        decision_data = parser.parse_text(text)
        db.save_decision(decision_data)
        
        print(f"Готово: {filename}")

if __name__ == "__main__":
    main()