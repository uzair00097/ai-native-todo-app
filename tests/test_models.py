"""Tests for data models."""

from datetime import datetime

from todo_app.models import (
    Priority,
    Status,
    Task,
    TaskNotFoundError,
    ValidationError,
)


class TestPriority:
    """Tests for Priority enum."""

    def test_priority_values(self) -> None:
        assert Priority.LOW.value == "low"
        assert Priority.MEDIUM.value == "medium"
        assert Priority.HIGH.value == "high"

    def test_priority_members(self) -> None:
        assert len(Priority) == 3


class TestStatus:
    """Tests for Status enum."""

    def test_status_values(self) -> None:
        assert Status.PENDING.value == "pending"
        assert Status.COMPLETED.value == "completed"

    def test_status_members(self) -> None:
        assert len(Status) == 2


class TestTask:
    """Tests for Task dataclass."""

    def test_task_creation_with_all_fields(self) -> None:
        now = datetime.now()
        task = Task(
            id=1,
            title="Test task",
            description="A description",
            priority=Priority.HIGH,
            status=Status.PENDING,
            created_at=now,
        )
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "A description"
        assert task.priority == Priority.HIGH
        assert task.status == Status.PENDING
        assert task.created_at == now

    def test_task_defaults(self) -> None:
        task = Task(id=1, title="Test")
        assert task.description == ""
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING
        assert isinstance(task.created_at, datetime)

    def test_task_equality(self) -> None:
        now = datetime.now()
        task1 = Task(id=1, title="Test", created_at=now)
        task2 = Task(id=1, title="Test", created_at=now)
        assert task1 == task2


class TestExceptions:
    """Tests for custom exceptions."""

    def test_task_not_found_error(self) -> None:
        error = TaskNotFoundError("Task #1 not found.")
        assert str(error) == "Task #1 not found."
        assert isinstance(error, Exception)

    def test_validation_error(self) -> None:
        error = ValidationError("Title cannot be empty.")
        assert str(error) == "Title cannot be empty."
        assert isinstance(error, Exception)
