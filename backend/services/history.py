import json
from datetime import datetime
from typing import Any, Dict, List

from backend.config import HISTORY_PATH


def load_query_history() -> List[Dict[str, Any]]:
    if not HISTORY_PATH.exists():
        return []

    try:
        content = HISTORY_PATH.read_text(encoding="utf-8").strip()
        return json.loads(content) if content else []
    except (json.JSONDecodeError, OSError):
        return []


def save_query_history(
    user_query: str,
    generated_sql: str,
    result: List[Dict[str, Any]],
) -> None:
    if not user_query.strip():
        return

    history = load_query_history()

    if history and history[-1].get("user_query") == user_query:
        return

    history.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user_query": user_query,
            "generated_sql": generated_sql,
            "result": result,
        }
    )

    HISTORY_PATH.write_text(json.dumps(history, indent=2), encoding="utf-8")
