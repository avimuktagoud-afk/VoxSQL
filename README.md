# VoxSQL

## Offline Voice-to-SQL Database Assistant

VoxSQL is an **offline-first, CPU-optimized AI application** that converts natural voice commands into SQL queries and retrieves structured data from a local SQLite database.

This project is built for the **Local AI CPU-First Hackathon**, where the goal is to prove that useful AI applications can run locally on normal laptops without GPUs, cloud APIs, or a constant internet connection.

---

## Problem Statement

Many organizations store important records in databases, but not everyone knows how to write SQL queries. In places like rural offices, schools, hospitals, NGOs, small businesses, and government departments, internet access may be limited or unavailable.

Most AI database assistants depend on cloud APIs, which creates problems such as:

* No access when internet is unavailable
* Privacy risks because data leaves the device
* High cost due to API usage
* Dependency on cloud GPUs
* Not suitable for confidential local records

VoxSQL solves this problem by allowing users to speak naturally and query a local database completely offline.

---

## Project Idea

The user speaks a question such as:

> Show all students from Hyderabad with marks above 80

VoxSQL converts the voice input into text, transforms the text into SQL, runs the SQL query on a local SQLite database, and displays the structured result.

---

## Core Objective

To build an offline AI assistant that can:

1. Accept voice input
2. Convert speech to text locally
3. Generate SQL from natural language locally
4. Execute SQL on a local SQLite database
5. Display structured results
6. Work without internet
7. Run only on CPU

---

## App Flow

```text
User Voice Input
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
Structured Result Output
```

---

## AI Workflow

### 1. Ingestion

The application accepts **voice input** from the user.

Example:

```text
Show all students from Hyderabad with marks above 80
```

---

### 2. Processing

The recorded voice is converted into text using an offline speech-to-text model.

Planned runtime:

```text
Whisper.cpp
```

Whisper.cpp is selected because it supports CPU-based offline transcription.

---

### 3. Transformation

The transcribed text is passed to a local small language model.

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

The result is displayed in structured format.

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
* CPU-only AI inference
* Voice-to-text conversion
* Natural language to SQL generation
* SQLite local database
* Structured table output
* Query history
* Error handling
* Local caching
* Air-gapped demo support
* No external API usage

---

## Tech Stack

### Frontend

* React
* Tailwind CSS
* Browser microphone recording

### Backend

* Python
* FastAPI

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

| Requirement            | Status  |
| ---------------------- | ------- |
| Works without internet | Yes     |
| No external APIs       | Yes     |
| Local inference        | Yes     |
| CPU-only processing    | Yes     |
| Local database         | Yes     |
| Graceful failure       | Planned |
| Local caching          | Planned |

---

## CPU-First Compliance

The application is designed to run on normal laptops without GPU support.

Planned CPU runtimes:

```text
Whisper.cpp
llama.cpp
SQLite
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

### Voice Command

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

## Project Structure

```text
voxsql/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── speech.py
│   │   ├── sql_generator.py
│   │   └── utils.py
│   │
│   ├── tests/
│   └── requirements.txt
│
├── models/
│   ├── whisper/
│   └── llama/
│
├── database/
│   └── voxsql.db
│
├── logs/
│   └── query_history.json
│
├── docs/
│   └── spec.md
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
└── .gitlab-ci.yml
```

---

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok",
  "offline_ready": true
}
```

---

### Voice Query

```http
POST /voice-query
```

Input:

```text
Audio file
```

Output:

```json
{
  "transcription": "Show students from Hyderabad",
  "sql": "SELECT * FROM students WHERE city = 'Hyderabad';",
  "result": []
}
```

---

### Text Query

```http
POST /text-query
```

Input:

```json
{
  "query": "Show students with marks above 80"
}
```

Output:

```json
{
  "sql": "SELECT * FROM students WHERE marks > 80;",
  "result": []
}
```

---

## Error Handling

VoxSQL handles common failures gracefully.

| Error                 | Handling                                 |
| --------------------- | ---------------------------------------- |
| Unclear voice input   | Ask user to repeat                       |
| Invalid SQL generated | Show safe error message                  |
| Database not found    | Show local DB missing warning            |
| Model not loaded      | Show model loading error                 |
| Slow inference        | Cache request and show processing status |
| No result found       | Display empty result message             |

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

Accuracy of converting voice commands into correct SQL queries.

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

Our team has two members. The work is divided clearly between planning, documentation, frontend, backend, AI integration, testing, and final demo preparation.

| Team Member | Phase 1 Responsibility                                             | Phase 2 Responsibility                                                             | Phase 3 Responsibility                                                     |
| ----------- | ------------------------------------------------------------------ | ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Member 1    | README.md, problem statement, project idea, workflow documentation | Frontend UI, microphone input, result display, query history                       | Documentation update, offline demo testing, final presentation explanation |
| Member 2    | Spec kit, technical architecture, database schema, AI workflow     | FastAPI backend, SQLite database, Whisper.cpp integration, SQL generation pipeline | CI checks, linting, security scan, repo audit                              |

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
| Setup FastAPI backend                         | Member 2     | 2 hours    | Phase 2      |
| Setup React frontend                          | Member 1     | 2 hours    | Phase 2      |
| Add voice recording UI                        | Member 1     | 2 hours    | Phase 2      |
| Integrate Whisper.cpp for speech-to-text      | Member 2     | 3 hours    | Phase 2      |
| Build text-to-SQL conversion pipeline         | Member 2     | 3 hours    | Phase 2      |
| Connect frontend with backend                 | Both Members | 2 hours    | Phase 2      |
| Add SQLite query execution                    | Member 2     | 2 hours    | Phase 2      |
| Display query results in UI                   | Member 1     | 1 hour     | Phase 2      |
| Add error handling and caching                | Both Members | 2 hours    | Phase 2      |
| Add README, LICENSE, CONTRIBUTING, CHANGELOG  | Member 1     | 1 hour     | Phase 3      |
| Add formatting, linting, and type checks      | Member 2     | 1 hour     | Phase 3      |
| Add security scan and test checks             | Member 2     | 1 hour     | Phase 3      |
| Final offline demo testing                    | Both Members | 1 hour     | Phase 3      |

---

## Phase 2 MVP Goal

Before lunch break, the MVP should demonstrate:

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
2. Local voice input
3. Local transcription
4. Local SQL generation
5. Local SQLite query execution
6. Structured output displayed
7. No cloud calls or external APIs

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

VoxSQL proves that useful AI can run locally on normal laptops using CPU-first tools. It makes database access easier by allowing users to ask questions through voice and receive structured results from a local database without internet access.
