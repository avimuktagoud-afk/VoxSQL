# VoxSQL User Manual

## Overview

VoxSQL is an offline-first, CPU-first application that helps users convert student data into structured results using natural language prompts.

Users can upload student data and ask questions such as:

```text
show students from section A
show students with marks above 90
show students from Hyderabad
```

VoxSQL converts the prompt into SQL, runs it on a local SQLite database, and displays the result.

---

## Key Features

* Offline-first local app
* CPU-only processing
* Streamlit user interface
* SQLite local database
* Natural language to SQL conversion
* CSV, Excel, or text-based student data support
* Result table display
* JSON output
* Query history

---

## How to Run

Open the project folder.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run app.py
```

The app will open in your browser.

Usually the local URL is:

```text
http://localhost:8501
```

---

## Backend API

If backend testing is needed, run:

```bash
python3 -m uvicorn backend.main:app --reload
```

Then open:

```text
http://127.0.0.1:8000/docs
```

---

## Using the App

### Step 1: Open VoxSQL

Run:

```bash
streamlit run app.py
```

Open the local browser link.

---

### Step 2: Upload Data

Upload a file containing student records.

Supported formats:

```text
CSV
Excel .xlsx
TXT
```

Example CSV:

```csv
name,roll_no,section,city,marks
Akhil,101,A,Hyderabad,92
Sneha,102,B,Bangalore,88
Rahul,103,A,Hyderabad,75
Meena,104,C,Chennai,95
Divya,105,A,Hyderabad,97
```

---

### Step 3: Check Data Preview

After uploading, VoxSQL shows a preview of the uploaded data.

The app normalizes columns by:

* converting names to lowercase
* removing extra spaces
* replacing spaces with underscores

Example:

```text
Roll No → roll_no
Student Name → student_name
```

---

### Step 4: Ask a Question

Type a natural language query.

Examples:

```text
show students from section A
```

```text
show students with marks above 90
```

```text
show students from Hyderabad
```

```text
show all students
```

---

### Step 5: View Generated SQL

VoxSQL displays the generated SQL.

Example:

```sql
SELECT * FROM uploaded_data WHERE LOWER(section) = 'a';
```

---

### Step 6: View Results

VoxSQL displays:

* structured table
* JSON output
* query history

---

## Example Queries

| User Prompt                       | Generated SQL                                                  |
| --------------------------------- | -------------------------------------------------------------- |
| show students from section A      | `SELECT * FROM uploaded_data WHERE LOWER(section) = 'a';`      |
| show students with marks above 90 | `SELECT * FROM uploaded_data WHERE marks > 90;`                |
| show students from Hyderabad      | `SELECT * FROM uploaded_data WHERE LOWER(city) = 'hyderabad';` |
| show all students                 | `SELECT * FROM uploaded_data;`                                 |

---

## Offline Usage

VoxSQL is designed to work offline after setup.

The app does not use:

* OpenAI API
* Gemini API
* Anthropic API
* cloud database
* external AI services
* GPU/CUDA

All data processing happens locally.

---

## Common Errors

### Streamlit command not found

Run:

```bash
pip install streamlit
```

---

### Backend not running

Run:

```bash
python3 -m uvicorn backend.main:app --reload
```

---

### Requirements error

Run:

```bash
pip install -r requirements.txt
```

Make sure Python version is compatible.

---

### No results found

This means no records match your query.

Try a simpler query:

```text
show all students
```

---

### Uploaded file not working

Check:

* file is CSV, XLSX, or TXT
* column names are valid
* file is not empty
* data is properly formatted

---

## Safety

VoxSQL only allows safe `SELECT` queries.

It blocks unsafe commands like:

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

---

## Demo Checklist

Before demo, check:

* App opens in browser
* File upload works
* Data preview appears
* Prompt generates SQL
* Result table appears
* JSON output appears
* Query history works
* Wi-Fi can be turned off after setup
