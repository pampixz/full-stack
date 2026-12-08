from datetime import datetime
from uuid import uuid4

from backend.app.models.entry import Entry


def auth_headers(client):
    email = f"contract-{uuid4().hex}@example.com"
    password = "123456"
    client.post("/api/v1/auth/register", json={"email": email, "password": password})
    response = client.post("/api/v1/auth/login", data={"username": email, "password": password})
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_contract_create_entry(client, db_session):
    headers = auth_headers(client)
    payload = {"text": "Сегодня хорошее настроение", "tags": ["радость"]}
    response = client.post("/api/v1/entries/", json=payload, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data["id"], int)
    assert data["text"] == payload["text"]
    assert data["tags"] == payload["tags"]
    assert datetime.fromisoformat(data["created_at"])
    entry = db_session.get(Entry, data["id"])
    assert entry is not None
    assert entry.text == payload["text"]
    assert entry.tags == "радость"


def test_contract_reject_short_text(client, db_session):
    headers = auth_headers(client)
    before = db_session.query(Entry).count()
    response = client.post("/api/v1/entries/", json={"text": "а", "tags": []}, headers=headers)
    assert response.status_code == 422
    assert any(
        error["loc"] == ["body", "text"] and error["type"] == "string_too_short"
        for error in response.json()["detail"]
    )
    assert db_session.query(Entry).count() == before


