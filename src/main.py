from fastapi import FastAPI

app = FastAPI(
    title="Smart Expense Tracker API",
    description="REST API for managing personal expenses",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Smart Expense Tracker API",
        "status": "Running"
    }