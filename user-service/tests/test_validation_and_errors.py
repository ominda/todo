"""Tests for input validation and error handling (Epic-8 stories 8-1 and 8-2)."""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestInputValidation:
    """Tests for story 8-1: Input Validation and Error Messages."""

    def test_register_with_invalid_email(self):
        """Should reject registration with invalid email format."""
        response = client.post("/api/v1/auth/register", json={
            "email": "not-an-email",
            "password": "ValidPass123",
            "name": "Test User"
        })
        assert response.status_code == 422
        data = response.json()
        assert data["code"] == "VALIDATION_ERROR"
        assert "email" in str(data.get("details", []))

    def test_register_with_short_password(self):
        """Should reject registration with password less than 8 characters."""
        response = client.post("/api/v1/auth/register", json={
            "email": "test@example.com",
            "password": "short",
            "name": "Test User"
        })
        assert response.status_code == 422
        data = response.json()
        assert data["code"] == "VALIDATION_ERROR"

    def test_register_with_empty_email(self):
        """Should reject registration with empty email."""
        response = client.post("/api/v1/auth/register", json={
            "email": "",
            "password": "ValidPass123",
            "name": "Test User"
        })
        assert response.status_code == 422

    def test_register_with_whitespace_name(self):
        """Should reject or normalize whitespace-only name."""
        response = client.post("/api/v1/auth/register", json={
            "email": "test@example.com",
            "password": "ValidPass123",
            "name": "   "
        })
        # Should either reject or normalize to None
        if response.status_code == 422:
            assert response.json()["code"] == "VALIDATION_ERROR"
        else:
            assert response.status_code == 201

    def test_register_success_with_valid_input(self):
        """Should register successfully with valid input."""
        response = client.post("/api/v1/auth/register", json={
            "email": "valid@example.com",
            "password": "ValidPass123",
            "name": "Valid User"
        })
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["email"] == "valid@example.com"
        assert "password_hash" not in data  # Sensitive field should not be exposed


class TestErrorHandling:
    """Tests for story 8-2: Graceful Error Handling."""

    def test_health_check_responds(self):
        """Health check should always respond with status."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data.get("status") == "healthy"
        assert data.get("service") == "user-service"

    def test_login_with_nonexistent_user(self):
        """Should handle login attempt for nonexistent user gracefully."""
        response = client.post("/api/v1/auth/login", json={
            "email": "nonexistent@example.com",
            "password": "password123"
        })
        assert response.status_code == 401

    def test_error_response_format(self):
        """Error responses should follow consistent format."""
        response = client.post("/api/v1/auth/register", json={
            "email": "invalid-email",
            "password": "pass"
        })
        assert response.status_code == 422
        data = response.json()
        assert "code" in data
        assert "message" in data
        assert "details" in data or data["details"] is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
