from fastapi.testclient import TestClient
from app.main import app
from jose import jwt
import pytest


client = TestClient(app)

JWT_SECRET = "secret"


def make_token(uid: str):
    return jwt.encode({"sub": uid}, JWT_SECRET, algorithm="HS256")


def test_project_crud_cycle():
    token = make_token("user-1")
    headers = {"Authorization": f"Bearer {token}"}

    # create
    r = client.post("/projects/", json={"name": "My Project", "description": "desc"}, headers=headers)
    assert r.status_code == 201
    data = r.json()
    pid = data["id"]
    assert data["name"] == "My Project"

    # get
    r = client.get(f"/projects/{pid}", headers=headers)
    assert r.status_code == 200

    # list
    r = client.get("/projects/", headers=headers)
    assert r.status_code == 200
    assert any(p["id"] == pid for p in r.json())

    # update
    r = client.patch(f"/projects/{pid}", json={"name": "New"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["name"] == "New"

    # delete
    r = client.delete(f"/projects/{pid}", headers=headers)
    assert r.status_code == 204
