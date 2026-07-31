# Smart Expense Tracker API

## What I Built

This project is a REST API built using FastAPI to manage personal expenses.

It supports:

- Add an expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense

Expense data is stored in a local JSON file (`data/expenses.json`).

---

## Project Structure

```
README.md
AI_NOTES.md
requirements.txt
src/
tests/
data/
```

---

## Install Dependencies

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

Swagger API documentation:

```
http://127.0.0.1:8000/docs
```

---

## Run the Tests

```bash
python -m pytest
```