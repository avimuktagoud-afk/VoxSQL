"""
SQL Validation Utilities
------------------------
Ensures only safe SELECT queries are executed.
"""

import re


FORBIDDEN_KEYWORDS = [
    "DROP",
    "DELETE",
    "UPDATE",
    "ALTER",
    "TRUNCATE",
    "INSERT",
    "CREATE",
    "REPLACE",
]


def validate_question(question: str) -> bool:
    """
    Validates the user's natural language question.
    """
    if not question:
        return False

    if not question.strip():
        return False

    return True


def validate_sql(sql: str) -> bool:
    """
    Ensures only SELECT queries are allowed.
    """

    if not sql:
        return False

    normalized_sql = sql.strip()
    sql_upper = normalized_sql.upper()

    if not sql_upper.startswith("SELECT"):
        return False

    if ";" in normalized_sql.rstrip(";"):
        return False

    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_upper):
            return False

    return True


if __name__ == "__main__":

    print(validate_question("Show all students"))
    print(validate_question(""))

    print(validate_sql("SELECT * FROM students"))
    print(validate_sql("DROP TABLE students"))
