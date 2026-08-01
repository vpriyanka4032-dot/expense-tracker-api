# Smart Expense Tracker API

A REST API built using **FastAPI** to manage personal expenses.

## Features

- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense

## Tech Stack

- Python 3
- FastAPI
- Pydantic
- Pytest

## Installation

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
pytest
```

## Project Structure

```
expense-tracker-api/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   ├── utils.py
│   └── expenses.json
│
└── tests/
    └── test_api.py
```