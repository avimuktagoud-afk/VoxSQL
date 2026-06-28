import json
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

    if "data analytics" in query:
        return "SELECT * FROM students WHERE course = 'Data Analytics';"

    if "all students" in query or "show students" in query:
        return "SELECT * FROM students;"

    return "SELECT * FROM students;"


def execute_sql_query(sql_query):
    """
    TODO: Replace this with teammate backend function.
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
            "name": "Meena",
            "age": 20,
            "city": "Hyderabad",
            "course": "Data Analytics",
            "marks": 88,
        },
    ]

    return sample_data

def add_custom_css():
    st.markdown(
        """
        <style>
        /* Main app background */
        .stApp {
            background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 50%, #ecfeff 100%);
        }

        /* Force normal Streamlit text to stay dark and visible */
        .stMarkdown,
        .stMarkdown p,
        .stMarkdown span,
        .stMarkdown div,
        .stText,
        label,
        p {
            color: #0f172a !important;
        }

        /* Input boxes */
        textarea,
        input {
            color: #0f172a !important;
            background-color: #ffffff !important;
        }

        /* Radio button text */
        div[role="radiogroup"] label,
        div[role="radiogroup"] span {
            color: #0f172a !important;
        }

        /* File uploader text */
        section[data-testid="stFileUploader"] label,
        section[data-testid="stFileUploader"] span,
        section[data-testid="stFileUploader"] p {
            color: #0f172a !important;
        }

        /* Hero section */
        .hero-box {
            background: linear-gradient(90deg, #4f46e5, #06b6d4);
            padding: 32px;
            border-radius: 22px;
            color: white !important;
            text-align: center;
            margin-bottom: 28px;
            box-shadow: 0 12px 30px rgba(79, 70, 229, 0.25);
        }

        .hero-box h1,
        .hero-box h3,
        .hero-box p {
            color: white !important;
        }

        /* Cards */
        .feature-card {
            background-color: #ffffff;
            padding: 22px;
            border-radius: 18px;
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.08);
            border: 1px solid #e2e8f0;
            min-height: 150px;
            margin-bottom: 15px;
        }

        .feature-card h4 {
            color: #4f46e5 !important;
            margin-bottom: 10px;
        }

        .feature-card p {
            color: #334155 !important;
        }

        /* About box */
        .info-box {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 18px;
            border-left: 6px solid #06b6d4;
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
            margin-bottom: 20px;
        }

        .info-box h3 {
            color: #1e293b !important;
        }

        .info-box p {
            color: #334155 !important;
        }

        /* Section titles */
        .section-title {
            color: #1e293b !important;
            font-size: 28px;
            font-weight: 700;
            margin-top: 20px;
            margin-bottom: 12px;
        }

        /* Badges */
        .small-badge {
            display: inline-block;
            background-color: #dcfce7;
            color: #166534 !important;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 14px;
            font-weight: 600;
            margin-right: 8px;
            margin-bottom: 8px;
        }

        .blue-badge {
            display: inline-block;
            background-color: #dbeafe;
            color: #1d4ed8 !important;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 14px;
            font-weight: 600;
            margin-right: 8px;
            margin-bottom: 8px;
        }

        .purple-badge {
            display: inline-block;
            background-color: #ede9fe;
            color: #6d28d9 !important;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 14px;
            font-weight: 600;
            margin-right: 8px;
            margin-bottom: 8px;
        }

        /* Button */
        .stButton > button {
            background: linear-gradient(90deg, #4f46e5, #06b6d4);
            color: white !important;
            border-radius: 12px;
            padding: 12px 24px;
            border: none;
            font-weight: 700;
            width: 100%;
        }

        .stButton > button:hover {
            background: linear-gradient(90deg, #4338ca, #0891b2);
            color: white !important;
            border: none;
        }

        /* Sidebar */
        div[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111827, #1e293b);
        }

        div[data-testid="stSidebar"] h1,
        div[data-testid="stSidebar"] h2,
        div[data-testid="stSidebar"] h3,
        div[data-testid="stSidebar"] p,
        div[data-testid="stSidebar"] span,
        div[data-testid="stSidebar"] div {
            color: white !important;
        }

        .sidebar-box {
            background-color: rgba(255, 255, 255, 0.12);
            padding: 14px;
            border-radius: 14px;
            margin-bottom: 12px;
            color: white !important;
        }

        .sidebar-box,
        .sidebar-box * {
            color: white !important;
        }

        /* Expander text */
        details,
        details summary,
        details p,
        details span {
            color: #0f172a !important;
        }

        /* Dataframe/table text */
        div[data-testid="stDataFrame"] {
            color: #0f172a !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

def main():
    st.set_page_config(
        page_title="VoxSQL",
        page_icon="🎙️",
        layout="wide",
    )

    add_custom_css()

    history = load_query_history()

    with st.sidebar:
        st.markdown("## 🎙️ VoxSQL")
        st.markdown("### Project Status")

        st.markdown(
            """
            <div class="sidebar-box">
                ✅ Offline-first<br>
                ✅ CPU-only<br>
                ✅ Streamlit UI<br>
                ✅ SQLite Local DB
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Team Role")
        st.markdown(
            """
            <div class="sidebar-box">
                👩‍💻 Member 1<br>
                Frontend Developer
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Query History")
        st.markdown(
            f"""
            <div class="sidebar-box">
                🕘 Total Queries: {len(history)}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="hero-box">
            <h1>🎙️ VoxSQL</h1>
            <h3>Offline Voice-to-SQL Database Assistant</h3>
            <p>Ask database questions using voice or text. Run everything locally, offline, and CPU-first.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <h4>⚡ Offline First</h4>
                <p>Works without internet. All processing stays on the local device.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <h4>🧠 CPU First</h4>
                <p>Designed for normal laptops without GPU or CUDA dependency.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="feature-card">
                <h4>🗄️ SQLite Powered</h4>
                <p>Runs generated SQL on a local SQLite database and displays results.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="info-box">
            <h3>About VoxSQL</h3>
            <p>
            VoxSQL converts natural language voice or text queries into SQL queries
            and displays structured results from a local database. It follows the hackathon
            rule of no cloud APIs, no GPU dependency, and offline-first execution.
            </p>
            <span class="small-badge">Offline</span>
            <span class="blue-badge">CPU Only</span>
            <span class="purple-badge">Open Source</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">📝 Ask Your Database</div>', unsafe_allow_html=True)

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

        st.info("💡 Try: Show students from Hyderabad with marks above 80")

    else:
        audio_file = st.file_uploader(
            "Upload audio file",
            type=["wav", "mp3", "m4a"],
        )

        if audio_file is not None:
            st.audio(audio_file)
            user_query = transcribe_audio(audio_file)

            st.success("Audio uploaded successfully!")

            st.markdown("### 🎧 Transcribed Text")
            st.info(user_query)
        else:
            st.warning("Upload an audio file to continue.")

    st.divider()

    generate_button = st.button("🚀 Generate SQL")

    if generate_button:
        if not user_query.strip():
            st.error("Please enter a text query or upload an audio file.")
            return

        try:
            with st.spinner("Generating SQL locally..."):
                generated_sql = generate_sql_from_text(user_query)

            with st.spinner("Executing query on local SQLite database..."):
                result = execute_sql_query(generated_sql)

            st.success("SQL generated successfully!")

            sql_col, status_col = st.columns([2, 1])

            with sql_col:
                st.markdown('<div class="section-title">💻 Generated SQL</div>', unsafe_allow_html=True)
                st.code(generated_sql, language="sql")

            with status_col:
                st.markdown('<div class="section-title">✅ Status</div>', unsafe_allow_html=True)
                st.success("Local query completed")
                st.info("No cloud API used")

            st.markdown('<div class="section-title">📊 Query Results</div>', unsafe_allow_html=True)

            if result:
                df = pd.DataFrame(result)
                st.dataframe(df, use_container_width=True)

                st.markdown('<div class="section-title">🧾 JSON Output</div>', unsafe_allow_html=True)
                st.json(result)
            else:
                st.warning("No records found.")

            save_query_history(user_query, generated_sql, result)

        except Exception as error:
            st.error(f"Something went wrong: {error}")

    st.divider()

    st.markdown('<div class="section-title">🕘 Local Query History</div>', unsafe_allow_html=True)

    updated_history = load_query_history()

    if updated_history:
        for index, item in enumerate(reversed(updated_history[-5:]), start=1):
            with st.expander(f"Query {index}: {item['user_query']}"):
                st.markdown("**Generated SQL:**")
                st.code(item["generated_sql"], language="sql")

                st.markdown("**Result:**")
                st.json(item["result"])
    else:
        st.info("No query history yet.")

    st.divider()

    st.caption(
        "VoxSQL Phase 2 Frontend | Member 1 | Streamlit UI | Offline-first | CPU-first"
    )


if __name__ == "__main__":
    main()