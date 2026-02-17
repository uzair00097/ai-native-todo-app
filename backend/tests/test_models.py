"""Tests for database models and Pydantic schemas."""

import pytest
from pydantic import ValidationError

from todo_api.models import Priority, TaskCreate, TaskResponse, TaskUpdate


class TestTaskCreate:
    """Tests for TaskCreate schema validation."""

    def test_valid_task(self) -> None:
        task = TaskCreate(title="Buy groceries", description="Milk", priority=Priority.HIGH)
        assert task.title == "Buy groceries"
        assert task.description == "Milk"
        assert task.priority == Priority.HIGH

    def test_defaults(self) -> None:
        task = TaskCreate(title="Test")
        assert task.description == ""
        assert task.priority == Priority.MEDIUM

    def test_empty_title_rejected(self) -> None:
        with pytest.raises(ValidationError):
            TaskCreate(title="")

    def test_whitespace_title_rejected(self) -> None:
        with pytest.raises(ValidationError):
            TaskCreate(title="   ")

    def test_title_stripped(self) -> None:
        task = TaskCreate(title="  Buy milk  ")
        assert task.title == "Buy milk"

    def test_title_too_long(self) -> None:
        with pytest.raises(ValidationError):
            TaskCreate(title="x" * 201)

    def test_title_at_max_length(self) -> None:
        task = TaskCreate(title="x" * 200)
        assert len(task.title) == 200


class TestTaskUpdate:
    """Tests for TaskUpdate schema validation."""

    def test_all_none(self) -> None:
        update = TaskUpdate()
        assert update.title is None
        assert update.description is None
        assert update.priority is None

    def test_partial_update(self) -> None:
        update = TaskUpdate(title="New Title")
        assert update.title == "New Title"
        assert update.description is None

    def test_empty_title_rejected(self) -> None:
        with pytest.raises(ValidationError):
            TaskUpdate(title="")

    def test_priority_update(self) -> None:
        update = TaskUpdate(priority=Priority.LOW)
        assert update.priority == Priority.LOW


class TestTaskResponse:
    """Tests for TaskResponse schema."""

    def test_from_dict(self) -> None:
        resp = TaskResponse(
            id=1,
            title="Test",
            description="",
            priority="medium",
            status="pending",
            created_at="2026-02-17T10:00:00Z",
        )
        assert resp.id == 1
        assert resp.title == "Test"
