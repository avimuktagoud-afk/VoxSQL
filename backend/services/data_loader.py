import re
from io import BytesIO, StringIO
from typing import BinaryIO, List

import pandas as pd

from backend.database.db import get_connection


def normalize_column_name(column: object) -> str:
    normalized = re.sub(r"[^0-9a-zA-Z]+", "_", str(column).strip().lower())
    normalized = normalized.strip("_")
    return normalized or "column"


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    seen: dict[str, int] = {}
    columns: List[str] = []

    for column in cleaned.columns:
        base_name = normalize_column_name(column)
        count = seen.get(base_name, 0)
        seen[base_name] = count + 1
        columns.append(base_name if count == 0 else f"{base_name}_{count + 1}")

    cleaned.columns = columns
    return cleaned


def parse_text_records(text: str) -> pd.DataFrame:
    records = []

    for block in re.split(r"\n\s*\n", text.strip()):
        record = {}
        for line in block.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
            elif "=" in line:
                key, value = line.split("=", 1)
            else:
                continue
            record[key.strip()] = value.strip()
        if record:
            records.append(record)

    if not records:
        raise ValueError("TXT file must be table-like or use key: value records.")

    return pd.DataFrame(records)


def parse_uploaded_file(file: BinaryIO, filename: str) -> pd.DataFrame:
    suffix = filename.rsplit(".", 1)[-1].lower()
    raw = file.read()

    if suffix == "csv":
        df = pd.read_csv(BytesIO(raw))
    elif suffix == "xlsx":
        df = pd.read_excel(BytesIO(raw))
    elif suffix == "txt":
        text = raw.decode("utf-8", errors="replace")
        first_line = text.strip().splitlines()[0] if text.strip() else ""
        looks_like_key_value = (
            (":" in text or "=" in text)
            and "," not in first_line
            and "\t" not in first_line
        )

        if looks_like_key_value:
            df = parse_text_records(text)
        else:
            try:
                df = pd.read_csv(StringIO(text), sep=None, engine="python")
            except Exception:
                df = parse_text_records(text)
    else:
        raise ValueError("Unsupported file type. Upload CSV, XLSX, or TXT.")

    df = df.dropna(how="all")
    return normalize_columns(df)


def save_dataframe_to_uploaded_data(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Uploaded file has no rows to save.")

    cleaned = normalize_columns(df)

    conn = get_connection()
    try:
        cleaned.to_sql("uploaded_data", conn, if_exists="replace", index=False)
    finally:
        conn.close()


def get_table_columns(table_name: str = "uploaded_data") -> List[str]:
    conn = get_connection()
    try:
        cursor = conn.execute(f"PRAGMA table_info({table_name})")
        return [row["name"] for row in cursor.fetchall()]
    finally:
        conn.close()
