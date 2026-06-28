"""
Rule-based SQL Generator.
This can later be replaced with a local LLM.
"""

import re

from backend.services.cache import (
    get_cached_query,
    set_cached_query,
)


def generate_sql(question: str) -> str:
    """
    Convert natural language into SQL.
    """

    cached = get_cached_query(question)

    if cached:
        return cached

    question = question.lower().strip()

    sql = "SELECT * FROM students;"

    # Show all students
    if "all students" in question:
        sql = "SELECT * FROM students;"

    # Count students
    elif "count" in question:
        sql = "SELECT COUNT(*) AS total_students FROM students;"

    # Average marks
    elif "average" in question:
        sql = "SELECT AVG(marks) AS average_marks FROM students;"

    # Highest marks
    elif "highest" in question:
        sql = """
        SELECT *
        FROM students
        ORDER BY marks DESC
        LIMIT 1;
        """

    # Lowest marks
    elif "lowest" in question:
        sql = """
        SELECT *
        FROM students
        ORDER BY marks ASC
        LIMIT 1;
        """

    # Top N students
    elif "top" in question:

        match = re.search(r"top\s+(\d+)", question)

        limit = match.group(1) if match else "5"

        sql = f"""
        SELECT *
        FROM students
        ORDER BY marks DESC
        LIMIT {limit};
        """

    # Students from city
    else:

        cities = [
            "hyderabad",
            "bangalore",
            "chennai",
            "delhi",
            "mumbai",
            "pune",
        ]

        for city in cities:

            if city in question:

                sql = (
                    "SELECT * FROM students "
                    f"WHERE LOWER(city)='{city}';"
                )

                break

        match = re.search(
            r"marks\s+(above|greater than)\s+(\d+)",
            question,
        )

        if match:

            marks = match.group(2)

            sql = (
                "SELECT * FROM students "
                f"WHERE marks>{marks};"
            )

    set_cached_query(question, sql)

    return sql


if __name__ == "__main__":

    print(generate_sql("show all students"))

    print(generate_sql("students in Hyderabad"))

    print(generate_sql("top 3 students"))

    print(generate_sql("average marks"))

    print(generate_sql("highest marks"))

    print(generate_sql("marks above 80"))