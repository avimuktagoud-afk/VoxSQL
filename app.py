import pandas as pd
import streamlit as st

from backend.database.db import initialize_database
from backend.services.data_loader import (
    get_table_columns,
    parse_uploaded_file,
    save_dataframe_to_uploaded_data,
)
from backend.services.history import load_query_history, save_query_history
from backend.services.query_executor import execute_query
from backend.services.sql_generator import generate_sql
from backend.services.whisper_service import transcribe_audio


def add_custom_css(theme: str):
    is_dark = theme == "Dark"
    app_bg = "#0b1220" if is_dark else "#f8fafc"
    panel_bg = "#111827" if is_dark else "#ffffff"
    sidebar_bg = "#020617" if is_dark else "#e5e7eb"
    text_color = "#f8fafc" if is_dark else "#111827"
    muted_color = "#cbd5e1" if is_dark else "#334155"
    border_color = "#334155" if is_dark else "#cbd5e1"
    input_bg = "#1f2937" if is_dark else "#ffffff"
    hero_bg = "#172554" if is_dark else "#0f172a"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: {app_bg};
            color: {text_color};
        }}
        .block-container {{
            padding-top: 2rem;
            max-width: 1180px;
        }}
        h1, h2, h3, h4, h5, h6, p, label, span,
        .stMarkdown, .stMarkdown p, .stMarkdown span,
        div[data-testid="stText"], div[data-testid="stCaptionContainer"] {{
            color: {text_color} !important;
        }}
        textarea, input, div[data-baseweb="select"] > div {{
            background: {input_bg} !important;
            color: {text_color} !important;
            border-color: {border_color} !important;
        }}
        section[data-testid="stFileUploader"] div {{
            color: {text_color} !important;
        }}
        div[data-testid="stAlert"] div {{
            color: #111827 !important;
        }}
        .hero {{
            background: {hero_bg};
            color: white;
            padding: 24px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        .hero h1,
        .hero p {{
            color: white !important;
            margin: 0;
        }}
        .metric-band {{
            background: {panel_bg};
            border: 1px solid {border_color};
            border-radius: 8px;
            padding: 14px;
            min-height: 88px;
        }}
        .metric-band strong {{
            color: {text_color} !important;
            display: block;
            margin-bottom: 6px;
        }}
        .metric-band span {{
            color: {muted_color} !important;
        }}
        div[data-testid="stSidebar"] {{
            background: {sidebar_bg};
        }}
        div[data-testid="stSidebar"] * {{
            color: {text_color} !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def run_local_query(user_query: str):
    generated_sql = generate_sql(user_query)
    result = execute_query(user_query, generated_sql)
    save_query_history(user_query, generated_sql, result)
    return generated_sql, result


def upload_data_section():
    st.subheader("Upload student data")
    uploaded_file = st.file_uploader(
        "Upload CSV, Excel (.xlsx), or TXT records",
        type=["csv", "xlsx", "txt"],
    )

    if uploaded_file is None:
        columns = get_table_columns()
        st.info("Using the local demo table until you upload your own data.")
        detected_columns = ", ".join(columns) if columns else "No table found"
        st.write("Detected columns:", detected_columns)
        return

    try:
        uploaded_file.seek(0)
        df = parse_uploaded_file(uploaded_file, uploaded_file.name)
        save_dataframe_to_uploaded_data(df)

        st.success(f"Saved {len(df)} rows into SQLite table `uploaded_data`.")
        st.write("Detected columns:", ", ".join(df.columns))
        st.dataframe(df.head(20), use_container_width=True)
    except Exception as error:
        st.error(f"Could not load this file: {error}")


def query_section():
    st.subheader("Ask your data")
    input_method = st.radio(
        "Choose input method",
        ["Text Query", "Voice Upload"],
        horizontal=True,
    )

    user_query = ""

    if input_method == "Text Query":
        user_query = st.text_area(
            "Enter your question",
            placeholder="show students from section A",
            height=110,
        )
    else:
        audio_file = st.file_uploader(
            "Upload audio file",
            type=["wav", "mp3", "m4a"],
        )
        if audio_file is not None:
            st.audio(audio_file)
            user_query = transcribe_audio(audio_file)
            st.info(user_query)
        else:
            st.warning("Upload an audio file or switch to text query.")

    examples = [
        "show students from section A",
        "show students from section B with marks above 75",
        "show students from Hyderabad",
        "show students with marks above 90",
        "show all students",
    ]
    st.caption("Try: " + " | ".join(examples))

    if not st.button("Generate SQL", use_container_width=True):
        return

    if not user_query.strip():
        st.error("Please enter a question first.")
        return

    try:
        with st.spinner("Generating SQL locally and querying SQLite..."):
            generated_sql, result = run_local_query(user_query)

        st.success("Query completed locally.")
        st.markdown("#### Generated SQL")
        st.code(generated_sql, language="sql")

        st.markdown("#### Result table")
        if result:
            st.dataframe(pd.DataFrame(result), use_container_width=True)
        else:
            st.warning("No records found.")

        st.markdown("#### JSON output")
        st.json(result)
    except Exception as error:
        st.error(f"Could not run query: {error}")


def history_section():
    st.subheader("Local query history")
    history = load_query_history()

    if not history:
        st.info("No query history yet.")
        return

    for index, item in enumerate(reversed(history[-5:]), start=1):
        user_query = item.get("user_query") or item.get("question") or "Query"
        with st.expander(f"{index}. {user_query}"):
            st.code(item.get("generated_sql") or item.get("sql", ""), language="sql")
            st.json(item.get("result", []))


def main():
    st.set_page_config(
        page_title="VoxSQL",
        page_icon="SQL",
        layout="wide",
    )
    initialize_database()

    history = load_query_history()

    with st.sidebar:
        st.title("VoxSQL")
        theme = st.radio("Mode", ["Light", "Dark"], horizontal=True)
        st.write("Offline-first")
        st.write("CPU-only")
        st.write("SQLite local DB")
        st.write(f"Queries saved: {len(history)}")
        st.divider()
        st.write("Supported files")
        st.write("CSV, XLSX, TXT")
        st.write("Audio: WAV, MP3, M4A")
        st.write("Samples in `samples/`")

    add_custom_css(theme)

    st.markdown(
        """
        <div class="hero">
            <h1>VoxSQL</h1>
            <p>
                Local student-data uploads, rule-based text-to-SQL,
                and SQLite results without cloud AI APIs.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            """
            <div class="metric-band">
                <strong>Offline local core</strong>
                <span>Streamlit calls backend Python functions directly.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="metric-band">
                <strong>Upload-ready</strong>
                <span>CSV, XLSX, and TXT records are stored in SQLite.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="metric-band">
                <strong>Safe SQL</strong>
                <span>Only SELECT queries are allowed.</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()
    upload_data_section()
    st.divider()
    query_section()
    st.divider()
    history_section()

    st.caption(
        "Core logic runs locally. SQLite is local. "
        "SQL generation is rule-based and CPU-only."
    )


if __name__ == "__main__":
    main()
