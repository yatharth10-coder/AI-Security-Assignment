# Python, API and Database Assignment

**Yatharth Ganeshe | BCA | Amity University Mumbai**

## Overview

This repository addresses Problem Statement 1: REST API integration, data processing, visualization, CSV import and database management.

| Task | Implementation |
|---|---|
| 1. API retrieval and database storage | [books_api.py](books_api.py) |
| 2. Data processing and visualization | [student_scores.py](student_scores.py) |
| 3. CSV data import to a database | [csv_import.py](csv_import.py), [users.csv](users.csv) |
| 4. Python project reference | [SENTINEL-XAI](https://github.com/yatharth10-coder/SENTINEL-XAI) |
| 5. Database code reference | [csv_import.py](csv_import.py) |

## Setup and execution

Python 3.9 or later is recommended. Open a terminal in this repository.

```bash
python -m pip install -r requirements.txt
python books_api.py
python student_scores.py
python csv_import.py
```

### Task 1: API data retrieval and storage

The script requests up to ten cybersecurity books from the public Open Library search API. It extracts title, author and first publication year from the JSON response, stores them in SQLite and displays database records. A unique book key and parameterized upsert prevent duplicate records on repeated runs. The API needs an internet connection. On a successful run, the script creates `books.db`.

### Task 2: Data processing and visualization

Because no student API URL was supplied, the script implements a local HTTP JSON endpoint using Python's standard library and fictional student scores. It retrieves the data using Requests, computes per-student averages and the average of all scores, and creates a labeled Matplotlib bar chart. The expected overall average is 85.33. The chart is saved to `student_scores.png`.

![Student score chart](student_scores.png)

### Task 3: CSV import

The sample CSV contains six fictional users. The script validates names and email formats, normalizes emails, inserts rows using parameterized SQL queries and prevents duplicate emails with a unique constraint. On the first run, six records are inserted into `users.db`; subsequent runs skip those records unless new valid users are supplied.

### Task 4: Python project reference

[SENTINEL-XAI](https://github.com/yatharth10-coder/SENTINEL-XAI) is an existing cybersecurity project focused on explainable intrusion detection. The repository link is provided as a portfolio reference.

### Task 5: Database code reference

The [CSV import implementation](csv_import.py) demonstrates table design, constraints, validation, parameterized queries and transaction management.

## Tests

```bash
python -m unittest -v
```

Tests cover book API response parsing using a mock, duplicate prevention in both databases, real local student HTTP requests, average calculation, and PNG chart generation. The live Open Library request was also tested successfully during preparation.

## Example outputs

The `outputs/` directory contains results generated during testing: SQLite databases, text outputs and automated test results. The book database was generated from a successful live Open Library request. The student and user datasets are fictional. Running the scripts creates fresh working databases in the root directory; example databases are not changed.

The current repository includes three scripts, sample data, a chart, documentation and tests. Verify that the linked portfolio project is appropriate for Task 4 before submitting.
