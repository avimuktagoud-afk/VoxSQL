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

    original_question = question
    question = question.lower().strip()

    table_name = "uploaded_data"
    conditions = []
    sql = f"SELECT * FROM {table_name};"

    section_match = re.search(r"\bsection\s+([a-z0-9]+)\b", question)
    if section_match:
        conditions.append(f"LOWER(section) = '{section_match.group(1).lower()}'")

    marks_match = re.search(
        r"\bmarks?\s+(?:above|greater than|more than|over)\s+(\d+(?:\.\d+)?)\b",
        question,
    )
    if marks_match:
        conditions.append(f"marks > {marks_match.group(1)}")

    known_cities = [
        "hyderabad",
        "bangalore",
        "bengaluru",
        "chennai",
        "delhi",
        "mumbai",
        "pune",
    ]
    city_match = re.search(r"\bfrom\s+([a-z ]+?)(?:\s+with|\s+where|$)", question)
    city = city_match.group(1).strip() if city_match else ""
    if city in known_cities:
        if city == "bengaluru":
            city = "bangalore"
        conditions.append(f"LOWER(city) = '{city}'")
    else:
        for known_city in known_cities:
            if known_city in question:
                city_value = "bangalore" if known_city == "bengaluru" else known_city
                conditions.append(f"LOWER(city) = '{city_value}'")
                break

    if conditions:
        sql = f"SELECT * FROM {table_name} WHERE {' AND '.join(conditions)};"
    elif "count" in question:
        sql = f"SELECT COUNT(*) AS total_students FROM {table_name};"
    elif "average" in question:
        sql = f"SELECT AVG(marks) AS average_marks FROM {table_name};"
    elif "highest" in question:
        sql = f"SELECT * FROM {table_name} ORDER BY marks DESC LIMIT 1;"
    elif "lowest" in question:
        sql = f"SELECT * FROM {table_name} ORDER BY marks ASC LIMIT 1;"
    elif "top" in question:
        match = re.search(r"top\s+(\d+)", question)
        limit = match.group(1) if match else "5"
        sql = f"SELECT * FROM {table_name} ORDER BY marks DESC LIMIT {limit};"

    set_cached_query(original_question, sql)

    return sql


if __name__ == "__main__":

    print(generate_sql("show all students"))
    print(generate_sql("show students from section A"))
    print(generate_sql("show students from section B with marks above 75"))
    print(generate_sql("show students from Hyderabad"))
    print(generate_sql("show students with marks above 90"))
