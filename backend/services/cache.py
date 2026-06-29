from typing import Optional

query_cache: dict[str, str] = {}


def get_cached_query(user_query: str) -> Optional[str]:
    return query_cache.get(user_query)


def set_cached_query(user_query: str, generated_sql: str) -> None:
    query_cache[user_query] = generated_sql


def clear_cache() -> None:
    query_cache.clear()
