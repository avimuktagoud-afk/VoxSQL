"""
Executes SQL queries on SQLite database.
"""

from backend.database.db import get_connection
from backend.utils.logger import log_query
from backend.utils.validator import validate_sql


def execute_query(question: str, sql: str):
    """
    Execute SQL and return JSON.
    """

    if not validate_sql(sql):
        raise ValueError("Unsafe SQL query.")

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(sql)

    rows = cursor.fetchall()

    result = [dict(row) for row in rows]

    log_query(
        question=question,
        sql=sql,
        rows=len(result),
    )

    conn.close()

    return result


if __name__ == "__main__":

    sql = "SELECT * FROM students;"

    result = execute_query(
        "show all students",
        sql,
    )

    print(result)