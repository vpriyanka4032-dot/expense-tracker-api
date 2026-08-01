from fastapi.testclient import TestClient

from src.main import app
from src.storage import save_expenses

client = TestClient(app)


def setup_function():
    """Reset the JSON file before each test."""
    save_expenses([])


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]


def test_add_expense():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 1500,
        "category": "Food",
        "date": "2026-07-31"
    }

    response = client.post("/expenses", json=expense)

    assert response.status_code == 201
    assert response.json()["expense"]["title"] == "Groceries"


def test_duplicate_expense():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 1500,
        "category": "Food",
        "date": "2026-07-31"
    }

    client.post("/expenses", json=expense)

    response = client.post("/expenses", json=expense)

    assert response.status_code == 400


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_filter_by_category():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 1500,
        "category": "Food",
        "date": "2026-07-31"
    }

    client.post("/expenses", json=expense)

    response = client.get("/expenses?category=Food")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_total():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 1500,
        "category": "Food",
        "date": "2026-07-31"
    }

    client.post("/expenses", json=expense)

    response = client.get("/expenses/total")

    assert response.status_code == 200
    assert response.json()["total"] == 1500


def test_delete_expense():
    expense = {
        "id": 1,
        "title": "Groceries",
        "amount": 1500,
        "category": "Food",
        "date": "2026-07-31"
    }

    client.post("/expenses", json=expense)

    response = client.delete("/expenses/1")

    assert response.status_code == 200


def test_delete_non_existing():
    response = client.delete("/expenses/100")

    assert response.status_code == 404