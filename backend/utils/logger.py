import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "history.json"


def log_query(question: str, sql: str, rows: int):
    """
    Save executed query information.
    """

    log = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "question": question,
        "sql": sql,
        "rows_returned": rows,
    }

    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []
    else:
        history = []

    history.append(log)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


if __name__ == "__main__":

    log_query(
        "Show all students",
        "SELECT * FROM students;",
        10,
    )

    print("✅ Log written successfully.")