"""Tests for authentication and JWT validation (Epic-8 stories 8-3 and 8-4)."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services import auth as auth_utils
from datetime import datetime, timedelta
from jose import jwt
import time
import os

client = TestClient(app)

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")
JWT_ALGORITHM = "HS256"


class TestAuthorizationEnforcement:
    """Tests for story 8-3: Unauthorized Access Prevention."""

    def test_missing_authorization_header_returns_401(self):
        """Should return 401 when Authorization header is missing."""
        response = client.get("/api/v1/users/me")
        assert response.status_code == 401
        data = response.json()
        if isinstance(data, dict) and "detail" in data:
            detail = data["detail"]
            if isinstance(detail, dict):
                assert detail.get("code") == "UNAUTHORIZED" or "Missing authorization" in detail.get("message", "")

    def test_invalid_auth_scheme_returns_401(self):
        """Should return 401 with invalid auth scheme (not Bearer)."""
        response = client.get("/api/v1/users/me", headers={"Authorization": "Basic abc123"})
        assert response.status_code == 401

    def test_malformed_token_returns_401(self):
        """Should return 401 with malformed token."""
        response = client.get("/api/v1/users/me", headers={"Authorization": "Bearer invalid-token"})
        assert response.status_code == 401

    def test_cross_user_access_returns_403(self):
        """Should return 403 when user tries to access another user's data."""
        # Register two users and get their tokens
        user1_resp = client.post("/api/v1/auth/register", json={
            "email": "user1@test.com",
            "password": "Password123"
        })
        user1_id = user1_resp.json()["id"]
        
        user2_resp = client.post("/api/v1/auth/register", json={
            "email": "user2@test.com",
            "password": "Password456"
        })
        
        # Log in as user1
        login_resp = client.post("/api/v1/auth/login", json={
            "email": "user1@test.com",
            "password": "Password123"
        })
        user1_token = login_resp.json()["access_token"]
        
        # Create a task for user1
        task_resp = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {user1_token}"},
            json={
                "title": "User1 Task",
                "description": "This is user1's task"
            }
        )
        task_id = task_resp.json()["id"]
        
        # Log in as user2
        login2_resp = client.post("/api/v1/auth/login", json={
            "email": "user2@test.com",
            "password": "Password456"
        })
        user2_token = login2_resp.json()["access_token"]
        
        # Try to access user1's task with user2's token - should get 403
        access_resp = client.get(
            f"/api/v1/tasks/{task_id}",
            headers={"Authorization": f"Bearer {user2_token}"}
        )
        assert access_resp.status_code == 403


class TestJWTValidation:
    """Tests for story 8-4: Authentication Validation (JWT)."""

    def test_token_contains_required_claims(self):
        """Generated tokens should contain sub, iat, and exp claims."""
        token, _ = auth_utils.create_access_token("test-user-id")
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        
        assert "sub" in payload
        assert payload["sub"] == "test-user-id"
        assert "iat" in payload
        assert "exp" in payload
        assert payload["exp"] > payload["iat"]

    def test_token_expiry_is_enforced(self):
        """Expired tokens should be rejected."""
        # Create a token with very short expiry (1 second)
        now = datetime.utcnow()
        exp = now + timedelta(seconds=1)
        payload = {"sub": "test-user", "iat": int(now.timestamp()), "exp": int(exp.timestamp())}
        expired_token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
        
        # Wait for token to expire
        time.sleep(2)
        
        # Try to use expired token - should get 401
        response = client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {expired_token}"}
        )
        assert response.status_code == 401

    def test_tampered_token_is_rejected(self):
        """Tokens with invalid signature should be rejected."""
        token, _ = auth_utils.create_access_token("test-user")
        
        # Tamper with the token (change a character)
        tampered = token[:-5] + "XXXXX"
        
        response = client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {tampered}"}
        )
        assert response.status_code == 401

    def test_token_expiry_defaults_to_reasonable_value(self):
        """Default token expiry should be reasonable (at least 1 hour)."""
        token, expires_in = auth_utils.create_access_token("test-user")
        
        # expires_in should be in seconds, and at least 3600 (1 hour)
        assert expires_in >= 3600

    def test_valid_token_succeeds(self):
        """Valid, unexpired tokens should be accepted."""
        # Register and login
        client.post("/api/v1/auth/register", json={
            "email": "validtoken@test.com",
            "password": "ValidPass123"
        })
        
        login_resp = client.post("/api/v1/auth/login", json={
            "email": "validtoken@test.com",
            "password": "ValidPass123"
        })
        token = login_resp.json()["access_token"]
        
        # Should be able to access protected endpoint
        response = client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
