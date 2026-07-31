from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200


def test_create_expense():
    response = client.post(
        "/expenses/",
        json={
            "title": "Pizza",
            "amount": 450,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    assert response.status_code == 201
    assert response.json()["success"] is True


def test_get_expenses():
    response = client.get("/expenses/")

    assert response.status_code == 200
    assert "data" in response.json()


def test_summary():
    response = client.get("/expenses/summary")

    assert response.status_code == 200
    assert "data" in response.json()