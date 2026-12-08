from uuid import uuid4
import pytest


def login(client):
    email = f"access-{uuid4().hex}@example.com"
    assert client.post("/api/v1/auth/register", json={"email": email, "password": "123456"}).status_code == 200
    response = client.post("/api/v1/auth/login", data={"username": email, "password": "123456"})
    assert response.status_code == 200
    return {"Authorization": "Bearer " + response.json()["access_token"]}


@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_foreign_entry_denied(client, method):
    owner, other = login(client), login(client)
    payload = {"text": "Private owner entry", "tags": ["private"]}
    created = client.post("/api/v1/entries/", headers=owner, json=payload)
    assert created.status_code == 201
    url = f"/api/v1/entries/{created.json()['id']}"
    kwargs = {"json": {"text": "Unauthorized change", "tags": []}} if method == "PUT" else {}
    denied = client.request(method, url, headers=other, **kwargs)
    assert denied.status_code == 404
    assert payload["text"] not in denied.text
    original = client.get(url, headers=owner)
    assert original.status_code == 200
    assert original.json()["text"] == payload["text"]
    assert original.json()["tags"] == payload["tags"]
