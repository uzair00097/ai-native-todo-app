"""Tests for API endpoints."""

import pytest
from fastapi.testclient import TestClient


class TestHealthCheck:
    """Tests for GET /health."""

    def test_health_check(self, client: TestClient) -> None:
        resp = client.get("/health")
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "healthy"
        assert data["database"] == "connected"


class TestCreateTask:
    """Tests for POST /api/v1/tasks."""

    def test_create_with_defaults(self, client: TestClient) -> None:
        resp = client.post("/api/v1/tasks", json={"title": "Buy groceries"})
        assert resp.status_code == 201
        data = resp.json()
        assert data["id"] is not None
        assert data["title"] == "Buy groceries"
        assert data["description"] == ""
        assert data["priority"] == "medium"
        assert data["status"] == "pending"
        assert "created_at" in data

    def test_create_with_all_fields(self, client: TestClient) -> None:
        resp = client.post(
            "/api/v1/tasks",
            json={"title": "Test", "description": "Desc", "priority": "high"},
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["title"] == "Test"
        assert data["description"] == "Desc"
        assert data["priority"] == "high"

    def test_create_empty_title_rejected(self, client: TestClient) -> None:
        resp = client.post("/api/v1/tasks", json={"title": ""})
        assert resp.status_code == 422

    def test_create_whitespace_title_rejected(self, client: TestClient) -> None:
        resp = client.post("/api/v1/tasks", json={"title": "   "})
        assert resp.status_code == 422

    def test_create_title_too_long(self, client: TestClient) -> None:
        resp = client.post("/api/v1/tasks", json={"title": "x" * 201})
        assert resp.status_code == 422

    def test_create_title_stripped(self, client: TestClient) -> None:
        resp = client.post("/api/v1/tasks", json={"title": "  Buy milk  "})
        assert resp.status_code == 201
        assert resp.json()["title"] == "Buy milk"


class TestListTasks:
    """Tests for GET /api/v1/tasks."""

    def test_empty_list(self, client: TestClient) -> None:
        resp = client.get("/api/v1/tasks")
        assert resp.status_code == 200
        assert resp.json() == []

    def test_list_multiple(self, client: TestClient) -> None:
        client.post("/api/v1/tasks", json={"title": "First"})
        client.post("/api/v1/tasks", json={"title": "Second"})
        resp = client.get("/api/v1/tasks")
        assert resp.status_code == 200
        assert len(resp.json()) == 2

    def test_filter_by_status(self, client: TestClient) -> None:
        client.post("/api/v1/tasks", json={"title": "Pending"})
        create_resp = client.post("/api/v1/tasks", json={"title": "Done"})
        task_id = create_resp.json()["id"]
        client.patch(f"/api/v1/tasks/{task_id}/toggle")
        resp = client.get("/api/v1/tasks?status=completed")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["title"] == "Done"

    def test_filter_by_priority(self, client: TestClient) -> None:
        client.post("/api/v1/tasks", json={"title": "Low", "priority": "low"})
        client.post("/api/v1/tasks", json={"title": "High", "priority": "high"})
        resp = client.get("/api/v1/tasks?priority=high")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["title"] == "High"

    def test_filter_by_status_and_priority(self, client: TestClient) -> None:
        client.post("/api/v1/tasks", json={"title": "Low pending", "priority": "low"})
        create_resp = client.post(
            "/api/v1/tasks", json={"title": "Low done", "priority": "low"}
        )
        task_id = create_resp.json()["id"]
        client.patch(f"/api/v1/tasks/{task_id}/toggle")
        resp = client.get("/api/v1/tasks?status=completed&priority=low")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 1
        assert data[0]["title"] == "Low done"


class TestGetTask:
    """Tests for GET /api/v1/tasks/{id}."""

    def test_get_existing(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        resp = client.get(f"/api/v1/tasks/{task_id}")
        assert resp.status_code == 200
        assert resp.json()["title"] == "Test"

    def test_get_nonexistent(self, client: TestClient) -> None:
        resp = client.get("/api/v1/tasks/999")
        assert resp.status_code == 404
        assert "not found" in resp.json()["detail"].lower()


class TestUpdateTask:
    """Tests for PATCH /api/v1/tasks/{id}."""

    def test_update_title(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Original"})
        task_id = create_resp.json()["id"]
        resp = client.patch(
            f"/api/v1/tasks/{task_id}", json={"title": "Updated"}
        )
        assert resp.status_code == 200
        assert resp.json()["title"] == "Updated"

    def test_update_priority(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        resp = client.patch(
            f"/api/v1/tasks/{task_id}", json={"priority": "high"}
        )
        assert resp.status_code == 200
        assert resp.json()["priority"] == "high"

    def test_update_description(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        resp = client.patch(
            f"/api/v1/tasks/{task_id}", json={"description": "New desc"}
        )
        assert resp.status_code == 200
        assert resp.json()["description"] == "New desc"

    def test_update_nonexistent(self, client: TestClient) -> None:
        resp = client.patch("/api/v1/tasks/999", json={"title": "Nope"})
        assert resp.status_code == 404

    def test_update_empty_title_rejected(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        resp = client.patch(f"/api/v1/tasks/{task_id}", json={"title": ""})
        assert resp.status_code == 422


class TestDeleteTask:
    """Tests for DELETE /api/v1/tasks/{id}."""

    def test_delete_success(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "To delete"})
        task_id = create_resp.json()["id"]
        resp = client.delete(f"/api/v1/tasks/{task_id}")
        assert resp.status_code == 204
        # Verify it's gone
        get_resp = client.get(f"/api/v1/tasks/{task_id}")
        assert get_resp.status_code == 404

    def test_delete_nonexistent(self, client: TestClient) -> None:
        resp = client.delete("/api/v1/tasks/999")
        assert resp.status_code == 404


class TestToggleTask:
    """Tests for PATCH /api/v1/tasks/{id}/toggle."""

    def test_toggle_pending_to_completed(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        resp = client.patch(f"/api/v1/tasks/{task_id}/toggle")
        assert resp.status_code == 200
        assert resp.json()["status"] == "completed"

    def test_toggle_completed_to_pending(self, client: TestClient) -> None:
        create_resp = client.post("/api/v1/tasks", json={"title": "Test"})
        task_id = create_resp.json()["id"]
        client.patch(f"/api/v1/tasks/{task_id}/toggle")
        resp = client.patch(f"/api/v1/tasks/{task_id}/toggle")
        assert resp.status_code == 200
        assert resp.json()["status"] == "pending"

    def test_toggle_nonexistent(self, client: TestClient) -> None:
        resp = client.patch("/api/v1/tasks/999/toggle")
        assert resp.status_code == 404
