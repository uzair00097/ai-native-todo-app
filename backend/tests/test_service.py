"""Tests for TodoService business logic."""

import pytest
from sqlmodel import Session

from todo_api.models import Priority, Status, TaskCreate, TaskUpdate
from todo_api.service import TaskNotFoundError, TodoService


class TestCreateTask:
    """Tests for TodoService.create_task()."""

    def test_create_with_defaults(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="Buy groceries"))
        assert task.id is not None
        assert task.title == "Buy groceries"
        assert task.description == ""
        assert task.priority == "medium"
        assert task.status == "pending"

    def test_create_with_all_fields(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(
            TaskCreate(title="Test", description="Desc", priority=Priority.HIGH)
        )
        assert task.description == "Desc"
        assert task.priority == "high"

    def test_create_auto_increment(self, session: Session) -> None:
        service = TodoService(session)
        t1 = service.create_task(TaskCreate(title="First"))
        t2 = service.create_task(TaskCreate(title="Second"))
        assert t1.id is not None
        assert t2.id is not None
        assert t2.id > t1.id


class TestGetAllTasks:
    """Tests for TodoService.get_all_tasks()."""

    def test_empty(self, session: Session) -> None:
        service = TodoService(session)
        assert service.get_all_tasks() == []

    def test_multiple(self, session: Session) -> None:
        service = TodoService(session)
        service.create_task(TaskCreate(title="First"))
        service.create_task(TaskCreate(title="Second"))
        tasks = service.get_all_tasks()
        assert len(tasks) == 2

    def test_filter_by_status(self, session: Session) -> None:
        service = TodoService(session)
        service.create_task(TaskCreate(title="Pending"))
        t2 = service.create_task(TaskCreate(title="Done"))
        assert t2.id is not None
        service.toggle_complete(t2.id)
        result = service.get_all_tasks(status=Status.COMPLETED)
        assert len(result) == 1
        assert result[0].title == "Done"

    def test_filter_by_priority(self, session: Session) -> None:
        service = TodoService(session)
        service.create_task(TaskCreate(title="Low", priority=Priority.LOW))
        service.create_task(TaskCreate(title="High", priority=Priority.HIGH))
        result = service.get_all_tasks(priority=Priority.HIGH)
        assert len(result) == 1
        assert result[0].title == "High"


class TestGetById:
    """Tests for TodoService.get_by_id()."""

    def test_existing(self, session: Session) -> None:
        service = TodoService(session)
        created = service.create_task(TaskCreate(title="Test"))
        assert created.id is not None
        found = service.get_by_id(created.id)
        assert found is not None
        assert found.title == "Test"

    def test_nonexistent(self, session: Session) -> None:
        service = TodoService(session)
        assert service.get_by_id(999) is None


class TestUpdateTask:
    """Tests for TodoService.update_task()."""

    def test_update_title(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="Original"))
        assert task.id is not None
        updated = service.update_task(task.id, TaskUpdate(title="Updated"))
        assert updated.title == "Updated"

    def test_update_priority(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="Test"))
        assert task.id is not None
        updated = service.update_task(task.id, TaskUpdate(priority=Priority.HIGH))
        assert updated.priority == "high"

    def test_update_nonexistent(self, session: Session) -> None:
        service = TodoService(session)
        with pytest.raises(TaskNotFoundError):
            service.update_task(999, TaskUpdate(title="Nope"))


class TestDeleteTask:
    """Tests for TodoService.delete_task()."""

    def test_delete_success(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="To delete"))
        assert task.id is not None
        assert service.delete_task(task.id) is True
        assert service.get_by_id(task.id) is None

    def test_delete_nonexistent(self, session: Session) -> None:
        service = TodoService(session)
        with pytest.raises(TaskNotFoundError):
            service.delete_task(999)


class TestToggleComplete:
    """Tests for TodoService.toggle_complete()."""

    def test_pending_to_completed(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="Test"))
        assert task.id is not None
        toggled = service.toggle_complete(task.id)
        assert toggled.status == "completed"

    def test_completed_to_pending(self, session: Session) -> None:
        service = TodoService(session)
        task = service.create_task(TaskCreate(title="Test"))
        assert task.id is not None
        service.toggle_complete(task.id)
        toggled = service.toggle_complete(task.id)
        assert toggled.status == "pending"

    def test_nonexistent(self, session: Session) -> None:
        service = TodoService(session)
        with pytest.raises(TaskNotFoundError):
            service.toggle_complete(999)
