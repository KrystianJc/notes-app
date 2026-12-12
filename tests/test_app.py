import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_ready(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ready"}


def test_add_and_list_note(client):
    response = client.post("/notes", json={"text": "test note"})
    assert response.status_code == 201
    note = response.get_json()
    assert note["text"] == "test note"

    response = client.get("/notes")
    assert note in response.get_json()