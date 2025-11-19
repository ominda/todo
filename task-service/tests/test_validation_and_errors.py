"""Task service validation and error handling tests (Epic-8 stories 8-1 and 8-2)."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services import auth as auth_utils

client = TestClient(app)


class TestTaskValidation:
    """Tests for story 8-1: Input Validation for task endpoints."""

    def test_create_task_with_empty_title_fails(self):
        """Should reject task creation with empty title."""
        # Get a valid token
        token, _ = auth_utils.create_access_token("test-user")
        
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={"title": "", "description": "Test"}
        )
        assert response.status_code == 422

    def test_create_task_with_title_too_long_fails(self):
        """Should reject task with title exceeding max length."""
        token, _ = auth_utils.create_access_token("test-user")
        
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={"title": "x" * 201}
        )
        assert response.status_code == 422

    def test_create_task_with_excessive_tags_fails(self):
        """Should reject task with more than 10 tags."""
        token, _ = auth_utils.create_access_token("test-user")
        
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "title": "Valid Title",
                "tags": [f"tag{i}" for i in range(15)]
            }
        )
        assert response.status_code == 422

    def test_create_task_with_valid_input_succeeds(self):
        """Should create task with valid input."""
        token, _ = auth_utils.create_access_token("test-user-2")
        
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "title": "Valid Task",
                "description": "Valid description",
                "priority": "High",
                "tags": ["urgent", "work"]
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Valid Task"
        assert len(data["tags"]) == 2


class TestTaskErrorHandling:
    """Tests for story 8-2: Error handling for task endpoints."""

    def test_get_nonexistent_task_returns_404(self):
        """Should return 404 for nonexistent task."""
        token, _ = auth_utils.create_access_token("test-user-3")
        
        response = client.get(
            "/api/v1/tasks/nonexistent-id",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 404

    def test_delete_nonexistent_task_returns_404(self):
        """Should return 404 when deleting nonexistent task."""
        token, _ = auth_utils.create_access_token("test-user-4")
        
        response = client.delete(
            "/api/v1/tasks/nonexistent-id",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 404

    def test_update_nonexistent_task_returns_404(self):
        """Should return 404 when updating nonexistent task."""
        token, _ = auth_utils.create_access_token("test-user-5")
        
        response = client.patch(
            "/api/v1/tasks/nonexistent-id",
            headers={"Authorization": f"Bearer {token}"},
            json={"status": "Done"}
        )
        assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
