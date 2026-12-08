from uuid import uuid4


def login(client):
    email = f"tag-{uuid4().hex}@example.com"
    password = "123456"
    assert client.post("/api/v1/auth/register", json={"email": email, "password": password}).status_code == 200
    response = client.post("/api/v1/auth/login", data={"username": email, "password": password})
    assert response.status_code == 200
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def create(client, headers, tags):
    response = client.post("/api/v1/entries/", headers=headers, json={"text": "Запись дневника", "tags": tags})
    assert response.status_code == 201
    return response.json()["id"]


def test_exact_tag_filter(client):
    headers = login(client)
    expected = create(client, headers, ["радость", "спорт"])
    create(client, headers, ["киберспорт"])
    create(client, login(client), ["спорт"])
    response = client.get("/api/v1/entries/", headers=headers, params={"tag": "СПОРТ", "page_size": 1})
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert [item["id"] for item in data["items"]] == [expected]


def test_partial_tag_does_not_match(client):
    headers = login(client)
    create(client, headers, ["киберспорт"])
    response = client.get("/api/v1/entries/", headers=headers, params={"tag": "спорт"})
    assert response.status_code == 200
    assert response.json()["items"] == []
    assert response.json()["total"] == 0
    invalid = client.get("/api/v1/entries/", headers=headers, params={"tag": "x" * 51})
    assert invalid.status_code == 422
    unfiltered = client.get("/api/v1/entries/", headers=headers)
    assert unfiltered.json()["total"] == 1


def test_text_and_date_filters(client):
    headers = login(client)

    first = client.post(
        "/api/v1/entries/",
        headers=headers,
        json={"text": "Morning walk", "tags": []}
    )
    assert first.status_code == 201
    expected = first.json()["id"]

    create(client, headers, ["other"])

    response = client.get(
        "/api/v1/entries/",
        headers=headers,
        params={"q": "Morning"}
    )
    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["items"][0]["id"] == expected

    response = client.get(
        "/api/v1/entries/",
        headers=headers,
        params={
            "date_from": "2000-01-01T00:00:00",
            "date_to": "2099-12-31T23:59:59"
        }
    )
    assert response.status_code == 200
    assert response.json()["total"] == 2

    response = client.get(
        "/api/v1/entries/",
        headers=headers,
        params={"date_to": "2000-01-01T00:00:00"}
    )
    assert response.status_code == 200
    assert response.json()["total"] == 0

    response = client.get(
        "/api/v1/entries/",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["total"] == 2
