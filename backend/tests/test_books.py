import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, engine, SessionLocal

client = TestClient(app)


# -----------------------------
# SETUP (Create fresh DB)
# -----------------------------
@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


# -----------------------------
# TEST CREATE BOOK
# -----------------------------
def test_create_book():
    response = client.post("/books/", json={
        "title": "Test Book",
        "author": "Test Author",
        "year": 2020
    })

    assert response.status_code == 201
    data = response.json()

    assert data["title"] == "Test Book"
    assert data["author"] == "Test Author"
    assert data["available"] is True


# -----------------------------
# TEST DUPLICATE BOOK
# -----------------------------
def test_duplicate_book():
    response = client.post("/books/", json={
        "title": "Test Book",
        "author": "Test Author",
        "year": 2020
    })

    assert response.status_code == 409


# -----------------------------
# TEST GET BOOKS
# -----------------------------
def test_get_books():
    response = client.get("/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


# -----------------------------
# TEST GET BOOK BY ID
# -----------------------------
def test_get_book_by_id():
    response = client.get("/books/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1


# -----------------------------
# TEST UPDATE BOOK
# -----------------------------
def test_update_book():
    response = client.put("/books/1", json={
        "title": "Updated Book"
    })

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Book"


# -----------------------------
# TEST BORROW BOOK
# -----------------------------
def test_borrow_book():
    response = client.post("/books/1/borrow")
    assert response.status_code == 200
    assert response.json()["available"] is False


# -----------------------------
# TEST BORROW AGAIN (FAIL)
# -----------------------------
def test_borrow_again():
    response = client.post("/books/1/borrow")
    assert response.status_code == 409


# -----------------------------
# TEST RETURN BOOK
# -----------------------------
def test_return_book():
    response = client.post("/books/1/return")
    assert response.status_code == 200
    assert response.json()["available"] is True


# -----------------------------
# TEST DELETE BOOK
# -----------------------------
def test_delete_book():
    response = client.delete("/books/1")
    assert response.status_code == 200


# -----------------------------
# TEST GET DELETED BOOK (FAIL)
# -----------------------------
def test_get_deleted_book():
    response = client.get("/books/1")
    assert response.status_code == 404