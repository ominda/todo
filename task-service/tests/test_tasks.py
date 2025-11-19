from fastapi.testclient import TestClient
from app.main import app
from jose import jwt
import os

client = TestClient(app)

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")


def make_token(user_id: str) -> str:
    payload = {"sub": user_id}
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def test_create_list_get_update_delete_task():
    # create a token for user
    user_id = "test-user-1"
    token = make_token(user_id)
    headers = {"Authorization": f"Bearer {token}"}

    # create
    r = client.post("/api/v1/tasks/", json={"title": "Test Task", "description": "desc"}, headers=headers)
    assert r.status_code == 201
    task = r.json()
    task_id = task["id"]

    # list
    r = client.get("/api/v1/tasks", headers=headers)
    assert r.status_code == 200
    assert any(t["id"] == task_id for t in r.json())

    # get
    r = client.get(f"/api/v1/tasks/{task_id}", headers=headers)
    assert r.status_code == 200

    # patch
    r = client.patch(f"/api/v1/tasks/{task_id}", json={"title": "Updated"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["title"] == "Updated"

    # delete
    r = client.delete(f"/api/v1/tasks/{task_id}", headers=headers)
    assert r.status_code == 204

    # get after delete
    r = client.get(f"/api/v1/tasks/{task_id}", headers=headers)
    assert r.status_code == 404
