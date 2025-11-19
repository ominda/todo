"""In-memory store used for dev scaffolding and tests.

This provides a simple key/value store keyed by email. It's intentionally
simple and will be replaced by a real database in later stories.
"""
from typing import Dict, Any
import uuid
from datetime import datetime

_USERS: Dict[str, Dict[str, Any]] = {}


def create_user(email: str, password_hash: str, name: str | None = None) -> Dict[str, Any]:
    user_id = str(uuid.uuid4())
    now = datetime.utcnow()
    user = {
        "id": user_id,
        "email": email,
        "password_hash": password_hash,
        "name": name,
        "created_at": now,
        "updated_at": now,
    }
    _USERS[email] = user
    return user


def get_user_by_email(email: str) -> Dict[str, Any] | None:
    return _USERS.get(email)


def get_user_by_id(user_id: str) -> Dict[str, Any] | None:
    for u in _USERS.values():
        if u["id"] == user_id:
            return u
    return None
