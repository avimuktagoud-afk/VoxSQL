---
title: VoxSQL
emoji: 🧠
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 8501
pinned: false
---
## Live Deployment

The VoxSQL web application is deployed and publicly accessible at:

https://varsh2007-voxsql.hf.space

# VoxSQL

## Offline Voice-to-SQL Database Assistant

VoxSQL is an **offline-first, CPU-optimized AI application** that converts natural voice or text commands into SQL queries and retrieves structured data from a local SQLite database.

This project is built for the **Local AI CPU-First Hackathon**, where the goal is to prove that useful AI applications can run locally on normal laptops without GPUs, cloud APIs, or a constant internet connection.

VoxSQL is deployed as a simple local web application using **Streamlit**.

---

## Current Local Run

Install dependencies from the project root:

```bash
pip install -r requirements.txt
```

Run the Streamlit frontend only:

```bash
streamlit run app.py
```

Run the FastAPI backend only:

```bash
python -m uvicorn backend.main:app --reload
```

Open backend docs at:

```text
http://127.0.0.1:8000/docs
```

Run both locally.

macOS/Linux:

```bash
bash start.sh
```

Windows:

```bat
start.bat
```

The Streamlit app can run by itself for offline local mode because it imports and calls the backend Python helpers directly. FastAPI remains available for API demos and documentation.

---

## Deployment Notes

VoxSQL is designed for local deployment on a normal laptop.

* Core logic runs locally
* SQLite is stored locally in `database/voxsql.db`
* Query history is stored locally in `logs/query_history.json`
* SQL generation is rule-based and local
* No OpenAI, Gemini, Anthropic, or other cloud AI APIs
* No CUDA, GPU, or cloud inference dependency
* CPU-only after dependencies are installed
* Uses relative project paths through `pathlib.Path`
* Works on macOS and Windows with Python 3.9 compatible dependencies

Supported uploads in the Streamlit app:

* CSV
* Excel `.xlsx`
* TXT records

Uploaded records are normalized and saved into the SQLite table `uploaded_data`.

Example prompts:

```text
show students from section A
show students from section B with marks above 75
show students from Hyderabad
show students with marks above 90
show all students
```

---

## Problem Statement

Many organizations store important records in databases, but not everyone knows how to write SQL queries. In places like rural offices, schools, hospitals, NGOs, small businesses, and government departments, internet access may be limited or unavailable.

Most AI database assistants depend on cloud APIs, which creates problems such as:

* No access when internet is unavailable
* Privacy risks because data leaves the device
* High cost due to API usage
* Dependency on cloud GPUs
* Not suitable for confidential local records

VoxSQL solves this problem by allowing users to speak or type naturally and query a local database completely offline.

---

## Project Idea

The user gives a command such as:

> Show all students from Hyderabad with marks above 80

VoxSQL converts the input into SQL, runs the SQL query on a local SQLite database, and displays the structured result in a Streamlit web interface.

---

## Core Objective

To build an offline AI assistant that can:

1. Accept voice or text input
2. Convert speech to text locally
3. Generate SQL from natural language locally
4. Execute SQL on a local SQLite database
5. Display structured results in Streamlit
6. Work without internet
7. Run only on CPU

---

## App Flow

```text
User Voice/Text Input
        ↓
Streamlit Web Interface
        ↓
Offline Speech-to-Text
        ↓
Text Normalization
        ↓
Local Small Language Model
        ↓
SQL Query Generation
        ↓
SQLite Database Execution
        ↓
Structured Result Output in Streamlit
```

---

## AI Workflow

### 1. Ingestion

The application accepts **voice input** or **text input** from the user.

Example:

```text
Show all students from Hyderabad with marks above 80
```

---

### 2. Processing

If the user gives voice input, the recorded audio is converted into text using an offline speech-to-text model.

Planned runtime:

```text
Whisper.cpp
```

Whisper.cpp is selected because it supports CPU-based offline transcription.

---

### 3. Transformation

The transcribed text or typed text is passed to a local small language model.

Planned runtime:

```text
llama.cpp
```

Planned model format:

```text
Quantized GGUF model
```

The model converts natural language into SQL.

Example:

```sql
SELECT * FROM students
WHERE city = 'Hyderabad'
AND marks > 80;
```

---

### 4. Storage

The data is stored locally using SQLite.

No cloud database is used.

---

### 5. Output

The result is displayed in the Streamlit interface in structured format.

Example:

```json
[
  {
    "id": 1,
    "name": "Akhil",
    "city": "Hyderabad",
    "marks": 92
  }
]
```

---

## Key Features

* Offline voice input
* Text input support
* CPU-only AI inference
* Voice-to-text conversion
* Natural language to SQL generation
* SQLite local database
* Streamlit web interface
* Structured table output
* Query history
* Error handling
* Local caching
* Air-gapped demo support
* No external API usage

---

## Tech Stack

### Web App / Deployment

* Streamlit
* Local browser-based interface
* Voice/text input screen
* SQL and results dashboard

### Backend Logic

* Python
* Local processing pipeline

### AI / ML

* Whisper.cpp for offline speech-to-text
* llama.cpp for local SQL generation
* Quantized GGUF small language model

### Database

* SQLite

### Storage

* Local SQLite database
* Local JSON logs for history and debugging

---

## Offline-First Compliance

VoxSQL follows the hackathon offline-first rules.

| Requirement               | Status  |
| ------------------------- | ------- |
| Works without internet    | Yes     |
| No external APIs          | Yes     |
| Local inference           | Yes     |
| CPU-only processing       | Yes     |
| Local database            | Yes     |
| Streamlit local interface | Yes     |
| Graceful failure          | Planned |
| Local caching             | Planned |

---

## CPU-First Compliance

The application is designed to run on normal laptops without GPU support.

Planned CPU runtimes:

```text
Whisper.cpp
llama.cpp
SQLite
Streamlit
```

No CUDA, GPU, or cloud inference will be used.

---

## Database Schema

For the MVP, we are using a sample local database.

### Students Table

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    city TEXT,
    course TEXT,
    marks INTEGER
);
```

### Example Records

```sql
INSERT INTO students (name, age, city, course, marks)
VALUES
('Akhil', 20, 'Hyderabad', 'Data Analytics', 92),
('Sneha', 21, 'Bangalore', 'Computer Science', 85),
('Ravi', 22, 'Hyderabad', 'AI', 76),
('Meena', 20, 'Chennai', 'Data Analytics', 88);
```

---

## Example Usage

### User Command

```text
Show students from Hyderabad with marks greater than 80
```

### Generated SQL

```sql
SELECT * FROM students
WHERE city = 'Hyderabad'
AND marks > 80;
```

### Output

```json
[
  {
    "id": 1,
    "name": "Akhil",
    "age": 20,
    "city": "Hyderabad",
    "course": "Data Analytics",
    "marks": 92
  }
]
```

---

## Streamlit Interface

The Streamlit app provides:

* Input box for natural language query
* Optional voice input upload/recording
* Display of transcribed text
* Display of generated SQL query
* Table view of SQLite results
* JSON view of output
* Query history
* Error messages for failed queries

---

## Project Structure

```text
voxsql/
├── app.py
├── backend/
│   ├── api/
│   ├── database/
│   ├── services/
│   ├── utils/
│   ├── config.py
│   └── main.py
├── database/
│   └── voxsql.db
├── logs/
│   └── query_history.json
├── README.md
├── requirements.txt
├── start.sh
└── start.bat
```

---

## Local Setup

### 1. Clone the Repository

```bash
git clone <repo-url>
cd voxsql
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Requirements

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit App

```bash
streamlit run app.py
```

The app will open in the browser locally.

---

## Requirements

Root `requirements.txt`:

```txt
streamlit
pandas
openpyxl
fastapi
uvicorn
pydantic
python-multipart
```

Note: `sqlite3` is included with Python by default.

---

## Error Handling

VoxSQL handles common failures gracefully.

| Error                   | Handling                                  |
| ----------------------- | ----------------------------------------- |
| Unclear voice input     | Ask user to repeat or type query manually |
| Invalid SQL generated   | Show safe error message                   |
| Database not found      | Show local DB missing warning             |
| Model not loaded        | Show model loading error                  |
| Slow inference          | Cache request and show processing status  |
| No result found         | Display empty result message              |
| Streamlit input missing | Ask user to enter or upload input         |

---

## Performance Goals

| Metric              | Target          |
| ------------------- | --------------- |
| CPU inference       | Yes             |
| RAM usage           | Under 2 GB      |
| Speech-to-text time | Under 5 seconds |
| SQL generation time | Under 5 seconds |
| Internet dependency | 0%              |
| Cloud API calls     | 0               |

---

## Validation Criteria

This project will be evaluated based on:

### 1. Model Performance

Accuracy of converting voice or text commands into correct SQL queries.

### 2. Resource Efficiency

CPU usage and memory footprint during local inference.

### 3. Offline Resiliency

The app must work when Wi-Fi is turned off.

### 4. Data Schema Alignment

The generated SQL must correctly match the local database schema.

---

## Phase 1 Plan

### Before 10 AM Submission

Phase 1 includes:

* GitLab repository setup
* README.md
* Spec kit
* Issues with assignee, estimate, and due date
* Work division plan

### Phase 1 Work Split

| Team Member | Responsibility                                |
| ----------- | --------------------------------------------- |
| Member 1    | README.md creation and project documentation  |
| Member 2    | Spec kit creation and technical specification |

---

## Work Division Plan

Our team has two members. The work is divided clearly between planning, documentation, Streamlit interface, AI integration, database setup, testing, and final demo preparation.

| Team Member | Phase 1 Responsibility                                             | Phase 2 Responsibility                                                             | Phase 3 Responsibility                                                     |
| ----------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Member 1    | README.md, problem statement, project idea, workflow documentation | Streamlit UI, input screen, result display, query history                          | Documentation update, offline demo testing, final presentation explanation |
| Member 2    | Spec kit, technical architecture, database schema, AI workflow     | SQLite database, Whisper.cpp integration, SQL generation pipeline, query execution | CI checks, linting, security scan, repo audit                              |

---

## GitLab Issues

| Issue                                         | Assignee     | Estimate   | Due Date     |
| --------------------------------------------- | ------------ | ---------- | ------------ |
| Setup GitLab repository                       | Both Members | 30 minutes | Before 10 AM |
| Write README.md                               | Member 1     | 1 hour     | Before 10 AM |
| Create project problem statement              | Member 1     | 30 minutes | Before 10 AM |
| Create app flow and AI workflow documentation | Member 1     | 30 minutes | Before 10 AM |
| Create spec kit                               | Member 2     | 1 hour     | Before 10 AM |
| Define technical architecture                 | Member 2     | 30 minutes | Before 10 AM |
| Define SQLite database schema                 | Member 2     | 30 minutes | Before 10 AM |
| Create work division plan                     | Both Members | 30 minutes | Before 10 AM |
| Setup Streamlit app                           | Member 1     | 2 hours    | Phase 2      |
| Add text input interface                      | Member 1     | 1 hour     | Phase 2      |
| Add voice input upload/record option          | Member 1     | 2 hours    | Phase 2      |
| Setup SQLite database                         | Member 2     | 2 hours    | Phase 2      |
| Integrate Whisper.cpp for speech-to-text      | Member 2     | 3 hours    | Phase 2      |
| Build text-to-SQL conversion pipeline         | Member 2     | 3 hours    | Phase 2      |
| Add SQLite query execution                    | Member 2     | 2 hours    | Phase 2      |
| Display query results in Streamlit            | Member 1     | 1 hour     | Phase 2      |
| Add error handling and caching                | Both Members | 2 hours    | Phase 2      |
| Add README, LICENSE, CONTRIBUTING, CHANGELOG  | Member 1     | 1 hour     | Phase 3      |
| Add formatting, linting, and type checks      | Member 2     | 1 hour     | Phase 3      |
| Add security scan and test checks             | Member 2     | 1 hour     | Phase 3      |
| Final offline demo testing                    | Both Members | 1 hour     | Phase 3      |

---

## Phase 2 MVP Goal

Before lunch break, the MVP should demonstrate:

* Streamlit web interface
* Voice input or text input
* Local transcription
* SQL generation
* SQLite query execution
* Result display
* Offline functionality

---

## Phase 3 Repo Audit Goal

Before 3 PM, the repository should include:

* README.md
* LICENSE
* CONTRIBUTING.md
* CHANGELOG.md
* Pre-commit checks
* CI pipeline
* Formatting check
* Lint check
* Type check
* Security scan
* Test cases
* Semantic commit format

At least 10 real checks should run locally or on GitLab Runner.

---

## License

This project uses a strong copyleft Free and Open Source Software license.

Recommended license:

```text
GNU Affero General Public License v3.0
```

---

## Demo Requirement

The final demo must show:

1. Wi-Fi turned off
2. Streamlit app running locally
3. Local voice or text input
4. Local transcription if voice input is used
5. Local SQL generation
6. Local SQLite query execution
7. Structured output displayed in Streamlit
8. No cloud calls or external APIs

---

## Team

Project Name:

```text
VoxSQL
```

Hackathon Theme:

```text
Local AI - CPU First
```

Project Type:

```text
Offline Voice-to-SQL Database Assistant
```

Deployment / Interface:

```text
Streamlit local web app
```

Team Size:

```text
2 Members
```

Phase 1 Responsibility:

```text
Member 1: README.md
Member 2: Spec Kit
```

---

## Conclusion

VoxSQL proves that useful AI can run locally on normal laptops using CPU-first tools. It makes database access easier by allowing users to ask questions through voice or text and receive structured results from a local SQLite database without internet access.
