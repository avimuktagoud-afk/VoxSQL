# VoxSQL Agents

This file explains the internal agents/modules used in VoxSQL.

VoxSQL is an offline-first, CPU-first app that converts uploaded student data into structured SQLite data and allows users to query it using natural language.

---

## Agent Overview

VoxSQL is divided into small local agents/modules.

Each agent performs one responsibility.

```text
User Input
   ↓
File Ingestion Agent
   ↓
Data Structuring Agent
   ↓
SQLite Storage Agent
   ↓
Prompt Understanding Agent
   ↓
SQL Generation Agent
   ↓
SQL Safety Agent
   ↓
Query Execution Agent
   ↓
Result Display Agent
```

---

## 1. File Ingestion Agent

### Purpose

Accepts uploaded files from the user.

### Input

Supported files:

```text
CSV
Excel .xlsx
TXT
```

### Output

Raw file data converted into a pandas DataFrame.

### Rules

* Must work locally.
* Must not call cloud APIs.
* Must show friendly error if file is invalid.

---

## 2. Data Structuring Agent

### Purpose

Converts uploaded data into structured format.

### Responsibilities

* Normalize column names.
* Remove extra spaces.
* Convert messy student records into rows.
* Prepare data for SQLite storage.

### Example

Input column:

```text
Roll No
```

Output column:

```text
roll_no
```

---

## 3. SQLite Storage Agent

### Purpose

Stores structured data in a local SQLite database.

### Table Name

```text
uploaded_data
```

### Database

```text
database/voxsql.db
```

### Rules

* Use relative paths.
* Create database folder if missing.
* Do not use cloud database.

---

## 4. Prompt Understanding Agent

### Purpose

Reads the user prompt and identifies filters.

### Example Prompts

```text
show students from section A
show students with marks above 90
show students from Hyderabad
show all students
```

### Extracted Conditions

```text
section = A
marks > 90
city = Hyderabad
```

---

## 5. SQL Generation Agent

### Purpose

Converts natural language prompt into SQL.

### Example

Prompt:

```text
show students from section A
```

Generated SQL:

```sql
SELECT * FROM uploaded_data WHERE LOWER(section) = 'a';
```

Prompt:

```text
show students with marks above 90
```

Generated SQL:

```sql
SELECT * FROM uploaded_data WHERE marks > 90;
```

---

## 6. SQL Safety Agent

### Purpose

Prevents unsafe database operations.

### Allowed

```text
SELECT
```

### Blocked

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

If unsafe SQL is detected, the app must show a friendly error.

---

## 7. Query Execution Agent

### Purpose

Runs safe SQL queries on the local SQLite database.

### Input

Generated SQL query.

### Output

Structured result rows.

### Output Formats

* Table
* JSON

---

## 8. Result Display Agent

### Purpose

Displays the final output in Streamlit.

### Shows

* Generated SQL
* Result table
* JSON output
* Query history
* Error messages

---

## 9. Query History Agent

### Purpose

Stores previous prompts and SQL results locally.

### File

```text
logs/query_history.json
```

### Rules

* Use UTF-8 encoding.
* Reset safely if corrupted.
* Do not store sensitive data unnecessarily.

---

## 10. Offline Compliance Agent

### Purpose

Ensures the project follows hackathon constraints.

### Checks

* No cloud AI APIs.
* No external inference.
* No GPU dependency.
* Local SQLite only.
* CPU-first execution.
* Relative paths only.

---

## Agent Responsibilities Summary

| Agent                      | Responsibility               |
| -------------------------- | ---------------------------- |
| File Ingestion Agent       | Read uploaded files          |
| Data Structuring Agent     | Normalize and structure data |
| SQLite Storage Agent       | Store data locally           |
| Prompt Understanding Agent | Understand user query        |
| SQL Generation Agent       | Convert prompt to SQL        |
| SQL Safety Agent           | Block unsafe SQL             |
| Query Execution Agent      | Run SQL locally              |
| Result Display Agent       | Show output                  |
| Query History Agent        | Save local history           |
| Offline Compliance Agent   | Ensure offline-first rules   |

---

## Development Notes

When adding new features:

* Keep logic local.
* Keep dependencies lightweight.
* Do not add cloud AI APIs.
* Do not hardcode system paths.
* Make sure the app runs on Windows and Mac.
* Make sure Streamlit can call backend logic directly.
* Keep FastAPI backend optional for API testing.
