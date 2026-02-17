"""Tests for TodoService business logic."""

import pytest

from todo_app.models import Priority, Status, TaskNotFoundError, ValidationError
from todo_app.service import TodoService


class TestAddTask:
    """Tests for TodoService.add_task()."""

    def test_add_task_with_defaults(self) -> None:
        service = TodoService()
        task = service.add_task("Buy groceries")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == ""
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING

    def test_add_task_with_all_fields(self) -> None:
        service = TodoService()
        task = service.add_task("Buy milk", "From the store", Priority.HIGH)
        assert task.title == "Buy milk"
        assert task.description == "From the store"
        assert task.priority == Priority.HIGH

    def test_add_task_auto_increment_id(self) -> None:
        service = TodoService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_empty_title_raises(self) -> None:
        service = TodoService()
        with pytest.raises(ValidationError):
            service.add_task("")

    def test_add_task_whitespace_title_raises(self) -> None:
        service = TodoService()
        with pytest.raises(ValidationError):
            service.add_task("   ")


class TestGetAllTasks:
    """Tests for TodoService.get_all_tasks()."""

    def test_empty_list(self) -> None:
        service = TodoService()
        assert service.get_all_tasks() == []

    def test_multiple_tasks_in_order(self) -> None:
        service = TodoService()
        service.add_task("First")
        service.add_task("Second")
        service.add_task("Third")
        tasks = service.get_all_tasks()
        assert len(tasks) == 3
        assert tasks[0].title == "First"
        assert tasks[1].title == "Second"
        assert tasks[2].title == "Third"


class TestGetById:
    """Tests for TodoService.get_by_id()."""

    def test_existing_id(self) -> None:
        service = TodoService()
        created = service.add_task("Test")
        found = service.get_by_id(created.id)
        assert found is not None
        assert found.id == created.id
        assert found.title == "Test"

    def test_nonexistent_id(self) -> None:
        service = TodoService()
        assert service.get_by_id(999) is None


class TestUpdateTask:
    """Tests for TodoService.update_task()."""

    def test_update_title(self) -> None:
        service = TodoService()
        task = service.add_task("Original")
        updated = service.update_task(task.id, title="Updated")
        assert updated.title == "Updated"

    def test_update_priority(self) -> None:
        service = TodoService()
        task = service.add_task("Test")
        updated = service.update_task(task.id, priority=Priority.HIGH)
        assert updated.priority == Priority.HIGH

    def test_update_multiple_fields(self) -> None:
        service = TodoService()
        task = service.add_task("Test")
        updated = service.update_task(
            task.id, title="New Title", description="New Desc", priority=Priority.LOW
        )
        assert updated.title == "New Title"
        assert updated.description == "New Desc"
        assert updated.priority == Priority.LOW

    def test_update_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(TaskNotFoundError):
            service.update_task(999, title="Nope")

    def test_update_empty_title_raises(self) -> None:
        service = TodoService()
        task = service.add_task("Test")
        with pytest.raises(ValidationError):
            service.update_task(task.id, title="")


class TestDeleteTask:
    """Tests for TodoService.delete_task()."""

    def test_successful_deletion(self) -> None:
        service = TodoService()
        task = service.add_task("To delete")
        assert service.delete_task(task.id) is True

    def test_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)

    def test_deleted_not_in_get_all(self) -> None:
        service = TodoService()
        task = service.add_task("To delete")
        service.delete_task(task.id)
        assert service.get_all_tasks() == []

    def test_id_not_reused(self) -> None:
        service = TodoService()
        task1 = service.add_task("First")
        service.delete_task(task1.id)
        task2 = service.add_task("Second")
        assert task2.id == 2


class TestToggleComplete:
    """Tests for TodoService.toggle_complete()."""

    def test_pending_to_completed(self) -> None:
        service = TodoService()
        task = service.add_task("Test")
        toggled = service.toggle_complete(task.id)
        assert toggled.status == Status.COMPLETED

    def test_completed_to_pending(self) -> None:
        service = TodoService()
        task = service.add_task("Test")
        service.toggle_complete(task.id)
        toggled = service.toggle_complete(task.id)
        assert toggled.status == Status.PENDING

    def test_nonexistent_raises(self) -> None:
        service = TodoService()
        with pytest.raises(TaskNotFoundError):
            service.toggle_complete(999)


class TestFilterByStatus:
    """Tests for TodoService.filter_by_status()."""

    def test_filter_pending(self) -> None:
        service = TodoService()
        service.add_task("Pending task")
        completed = service.add_task("Completed task")
        service.toggle_complete(completed.id)
        result = service.filter_by_status(Status.PENDING)
        assert len(result) == 1
        assert result[0].title == "Pending task"

    def test_filter_no_matches(self) -> None:
        service = TodoService()
        service.add_task("Pending task")
        assert service.filter_by_status(Status.COMPLETED) == []


class TestFilterByPriority:
    """Tests for TodoService.filter_by_priority()."""

    def test_filter_high(self) -> None:
        service = TodoService()
        service.add_task("Low task", priority=Priority.LOW)
        service.add_task("High task", priority=Priority.HIGH)
        result = service.filter_by_priority(Priority.HIGH)
        assert len(result) == 1
        assert result[0].title == "High task"

    def test_filter_no_matches(self) -> None:
        service = TodoService()
        service.add_task("Medium task")
        assert service.filter_by_priority(Priority.HIGH) == []
