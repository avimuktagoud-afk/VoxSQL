import sqlite3

from backend.config import DB_PATH


def get_connection():
    """
    Returns a SQLite connection.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    """
    Create local demo tables so the app works immediately after setup.
    Uploaded files replace the uploaded_data table.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        city TEXT,
        section TEXT,
        course TEXT,
        marks INTEGER
    )
    """)

    cursor.execute("PRAGMA table_info(students)")
    student_columns = {row["name"] for row in cursor.fetchall()}
    if "section" not in student_columns:
        cursor.execute("ALTER TABLE students ADD COLUMN section TEXT DEFAULT 'A'")

    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            """
            INSERT INTO students
            (name, age, city, section, course, marks)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            [
                ("Akhil", 20, "Hyderabad", "A", "AI", 92),
                ("Sneha", 21, "Bangalore", "B", "CSE", 88),
                ("Rahul", 22, "Hyderabad", "A", "ECE", 75),
                ("Meena", 20, "Chennai", "B", "Data Science", 95),
                ("Ravi", 21, "Mumbai", "A", "AI", 81),
                ("Anjali", 22, "Delhi", "B", "IT", 89),
                ("Kiran", 20, "Hyderabad", "A", "AI", 78),
                ("Priya", 21, "Pune", "B", "CSE", 84),
            ],
        )

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS uploaded_data AS
    SELECT name, age, city, section, course, marks FROM students
    """)

    conn.commit()
    conn.close()
