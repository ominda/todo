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


def test_history_events_on_lifecycle():
    user_id = "history-user"
    token = make_token(user_id)
    headers = {"Authorization": f"Bearer {token}"}

    r = client.post("/api/v1/tasks/", json={"title": "H1"}, headers=headers)
    assert r.status_code == 201
    task = r.json()
    tid = task["id"]

    # update
    client.patch(f"/api/v1/tasks/{tid}", json={"status": "Done"}, headers=headers)

    # history
    r = client.get(f"/api/v1/tasks/{tid}/history", headers=headers)
    assert r.status_code == 200
    events = r.json()
    assert any(e["event_type"] == "created" for e in events)
    assert any(e["event_type"] in ("status_changed", "updated") for e in events)
