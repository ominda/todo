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


def test_status_distribution_and_progress():
    user_id = "metrics-user"
    token = make_token(user_id)
    headers = {"Authorization": f"Bearer {token}"}

    # create tasks with different statuses and projects
    client.post("/api/v1/tasks/", json={"title": "T1", "status": "Not Started"}, headers=headers)
    client.post("/api/v1/tasks/", json={"title": "T2", "status": "In Progress", "project_id": "p1"}, headers=headers)
    client.post("/api/v1/tasks/", json={"title": "T3", "status": "Done", "project_id": "p1"}, headers=headers)

    r = client.get("/api/v1/metrics/status-distribution", headers=headers)
    assert r.status_code == 200
    data = r.json()
    assert data["total"] >= 3
    assert "not started" in data["counts"] or "in progress" in data["counts"] or "done" in data["counts"]

    # progress (window default 30 days)
    r = client.get("/api/v1/metrics/progress", headers=headers)
    assert r.status_code == 200
    p = r.json()
    assert "completed_ratio" in p
