from backend.database.db import get_connection
from backend.database.models import create_tables


def seed_database():
    create_tables()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    count = cursor.fetchone()[0]

    if count == 0:
        students = [
            ("Akhil", 20, "Hyderabad", "AI", 92),
            ("Sneha", 21, "Bangalore", "CSE", 88),
            ("Rahul", 22, "Hyderabad", "ECE", 75),
            ("Meena", 20, "Chennai", "Data Science", 95),
            ("Ravi", 21, "Mumbai", "AI", 81),
            ("Anjali", 22, "Delhi", "IT", 89),
            ("Kiran", 20, "Hyderabad", "AI", 78),
            ("Priya", 21, "Pune", "CSE", 84),
            ("Vikram", 23, "Chennai", "Mechanical", 73),
            ("Divya", 20, "Hyderabad", "Data Science", 97),
        ]

        cursor.executemany(
            """
            INSERT INTO students
            (name, age, city, course, marks)
            VALUES (?, ?, ?, ?, ?)
            """,
            students,
        )

        conn.commit()
        print("✅ Sample data inserted.")

    else:
        print("ℹ️ Database already contains data.")

    conn.close()


if __name__ == "__main__":
    seed_database()