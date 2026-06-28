# Contributing to VoxSQL

Thank you for contributing to VoxSQL.

VoxSQL is an offline-first, CPU-first application that converts unstructured or semi-structured student data into structured SQLite data and allows users to ask natural language questions that are converted into SQL.

---

## Project Rules

Before contributing, make sure your changes follow these rules:

* Do not use cloud AI APIs.
* Do not use OpenAI, Gemini, Anthropic, or external AI services.
* Do not add GPU or CUDA dependency.
* Use CPU-only local processing.
* Use relative paths only.
* Do not use hardcoded paths like `C:\Users\...` or `/Users/...`.
* Keep dependencies simple and Python 3.9 compatible.
* Do not commit `.venv`, `__pycache__`, `.DS_Store`, or local temporary files.
* Keep the app offline-first.

---

## Project Structure

```text
voxsql/
├── README.md
├── app.py
├── backend/
│   ├── api/
│   ├── database/
│   ├── services/
│   └── utils/
├── database/
│   └── voxsql.db
├── logs/
│   └── query_history.json
└── requirements.txt
```

---

## Setup

Clone the repository:

```bash
git clone <repo-url>
cd voxsql
```

Create virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

For Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Run the FastAPI backend if needed:

```bash
python3 -m uvicorn backend.main:app --reload
```

Open backend docs:

```text
http://127.0.0.1:8000/docs
```

---

## Branch Naming

Use clear branch names:

```text
feature/file-upload
feature/sql-generator
fix/backend-requirements
style/frontend-ui
docs/user-manual
```

---

## Commit Message Format

Use semantic commit messages:

```text
feat: add file upload support
fix: resolve backend dependency issue
docs: add user manual
style: improve Streamlit UI
test: verify query flow
```

---

## Merge Request Checklist

Before creating a merge request, check:

* App runs locally.
* No cloud APIs added.
* No hardcoded paths.
* Requirements install correctly.
* Streamlit app opens.
* Backend runs if required.
* Query flow works.
* README or docs updated if needed.

---

## Testing

Test with sample prompts:

```text
show students from section A
show students with marks above 90
show students from Hyderabad
show all students
```

Expected behavior:

* SQL should be generated.
* Only safe `SELECT` queries should run.
* Results should display as table and JSON.
* Query history should update.

---

## Security Rules

The app must block unsafe SQL commands such as:

```text
DELETE
DROP
UPDATE
INSERT
ALTER
TRUNCATE
CREATE
REPLACE
```

Only `SELECT` queries should be executed.

---

## Contribution Goal

Every contribution should help VoxSQL become more:

* Offline-first
* CPU-first
* Easy to run
* Easy to understand
* Safe for local data
* Useful for converting unstructured data into structured results
