import json
import os
from pathlib import Path

import pandas as pd
import streamlit as st


HISTORY_PATH = Path("logs/query_history.json")


def load_query_history():
    """Load query history from local JSON file."""
    if not HISTORY_PATH.exists():
        return []

    try:
        with open(HISTORY_PATH, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, OSError):
        return []


def save_query_history(user_query, generated_sql, result):
    """Save query history locally."""
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)

    history = load_query_history()

    history.append(
        {
            "user_query": user_query,
            "generated_sql": generated_sql,
            "result": result,
        }
    )

    with open(HISTORY_PATH, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


def transcribe_audio(audio_file):
    """
    TODO: Connect this with backend Whisper.cpp integration.
    Temporary frontend placeholder for demo.
    """
    if audio_file is None:
        return ""

    return "Show students from Hyderabad with marks above 80"


def generate_sql_from_text(text_query):
    """
    TODO: Connect this with backend local text-to-SQL model.
    Temporary rule-based fallback for frontend demo.
    """
    query = text_query.lower()

    if "hyderabad" in query and ("above 80" in query or "greater than 80" in query):
        return "SELECT * FROM students WHERE city = 'Hyderabad' AND marks > 80;"

    if "hyderabad" in query:
        return "SELECT * FROM students WHERE city = 'Hyderabad';"

    if "marks" in query and ("above" in query or "greater" in query):
        return "SELECT * FROM students WHERE marks > 80;"

    return "SELECT * FROM students;"


def execute_sql_query(sql_query):
    """
    TODO: Replace with teammate backend function.
    Temporary sample output for frontend display.
    """
    sample_data = [
        {
            "id": 1,
            "name": "Akhil",
            "age": 20,
            "city": "Hyderabad",
            "course": "Data Analytics",
            "marks": 92,
        },
        {
            "id": 2,
            "name": "Meena",
            "age": 20,
            "city": "Hyderabad",
            "course": "Data Analytics",
            "marks": 88,
        },
    ]

    return sample_data


def main():
    st.set_page_config(
        page_title="VoxSQL",
        page_icon="🎙️",
        layout="wide",
    )

    st.title("🎙️ VoxSQL")
    st.subheader("Offline Voice-to-SQL Database Assistant")

    history = load_query_history()

    with st.sidebar:
        st.header("Project Status")
        st.success("Offline-first")
        st.success("CPU-only")
        st.info("Interface: Streamlit")
        st.info("Database: SQLite")
        st.write("Team Role: Member 1 - Frontend")
        st.write(f"Query History: {len(history)}")

    st.markdown(
        """
        VoxSQL converts natural language voice or text queries into SQL
        and displays structured results from a local SQLite database.
        """
    )

    st.divider()

    st.header("Ask Your Database")

    input_method = st.radio(
        "Choose input method",
        ["Text Query", "Voice Upload"],
        horizontal=True,
    )

    user_query = ""

    if input_method == "Text Query":
        user_query = st.text_area(
            "Enter your question",
            placeholder="Example: Show students from Hyderabad with marks above 80",
            height=120,
        )

    else:
        audio_file = st.file_uploader(
            "Upload audio file",
            type=["wav", "mp3", "m4a"],
        )

        if audio_file is not None:
            st.audio(audio_file)
            user_query = transcribe_audio(audio_file)
            st.write("Transcribed Text:")
            st.info(user_query)

    generate_button = st.button("Generate SQL", type="primary")

    if generate_button:
        if not user_query.strip():
            st.error("Please enter a text query or upload an audio file.")
            return

        try:
            generated_sql = generate_sql_from_text(user_query)
            result = execute_sql_query(generated_sql)

            st.success("SQL generated successfully!")

            st.subheader("Generated SQL")
            st.code(generated_sql, language="sql")

            st.subheader("Query Results")

            if result:
                df = pd.DataFrame(result)
                st.dataframe(df, use_container_width=True)

                st.subheader("JSON Output")
                st.json(result)
            else:
                st.warning("No records found.")

            save_query_history(user_query, generated_sql, result)

        except Exception as error:
            st.error(f"Something went wrong: {error}")

    st.divider()

    st.header("Local Query History")

    updated_history = load_query_history()

    if updated_history:
        for index, item in enumerate(reversed(updated_history[-5:]), start=1):
            with st.expander(f"Query {index}: {item['user_query']}"):
                st.code(item["generated_sql"], language="sql")
                st.json(item["result"])
    else:
        st.info("No query history yet.")


if __name__ == "__main__":
    main()