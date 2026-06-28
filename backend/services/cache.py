"""
Simple in-memory cache for generated SQL queries.
"""

cache = {}


def get_cached_query(question: str):
    """
    Return cached SQL query if available.
    """
    return cache.get(question.lower())


def set_cached_query(question: str, sql: str):
    """
    Store SQL query in cache.
    """
    cache[question.lower()] = sql


if __name__ == "__main__":
    set_cached_query("show all students", "SELECT * FROM students;")
    print(get_cached_query("show all students"))