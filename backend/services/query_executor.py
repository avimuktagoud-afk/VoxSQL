"""
Executes SQL queries on SQLite database.
"""

from backend.database.db import get_connection
from backend.utils.validator import validate_sql


def execute_query(question: str, sql: str):
    """
    Execute SQL and return JSON.
    """

    if not validate_sql(sql):
        raise ValueError("Only safe SELECT queries are allowed.")

    conn = get_connection()

    cursor = conn.cursor()

    try:
        cursor.execute(sql)

        rows = cursor.fetchall()

        result = [dict(row) for row in rows]

    finally:
        conn.close()

    return result


if __name__ == "__main__":

    sql = "SELECT * FROM uploaded_data;"

    result = execute_query(
        "show all students",
        sql,
    )

    print(result)
