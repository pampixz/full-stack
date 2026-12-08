from uuid import uuid4


def test_logout_revokes_refresh_token(client):
    email = f"release-{uuid4().hex}@example.com"
    assert client.post("/api/v1/auth/register", json={"email": email, "password": "123456"}).status_code == 200
    response = client.post("/api/v1/auth/login", data={"username": email, "password": "123456"})
    assert response.status_code == 200
    data = {"refresh_token": response.json()["refresh_token"]}
    assert client.post("/api/v1/auth/logout", json=data).status_code == 200
    assert client.post("/api/v1/auth/refresh", json=data).status_code == 401
