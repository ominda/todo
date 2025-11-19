from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_and_login_and_me():
    email = "alice@example.com"
    pw = "Str0ng!Pass"

    # register
    r = client.post("/api/v1/auth/register", json={"email": email, "password": pw, "name": "Alice"})
    assert r.status_code == 201
    data = r.json()
    assert data["email"] == email

    # login
    r = client.post("/api/v1/auth/login", json={"email": email, "password": pw})
    assert r.status_code == 200
    token = r.json().get("access_token")
    assert token

    # get me
    headers = {"Authorization": f"Bearer {token}"}
    r = client.get("/api/v1/users/me", headers=headers)
    assert r.status_code == 200
    me = r.json()
    assert me["email"] == email
