"""Business logic for the to-do application."""

from datetime import datetime

from todo_app.models import (
    Priority,
    Status,
    Task,
    TaskNotFoundError,
    ValidationError,
)


class TodoService:
    """In-memory task management service.

    Provides CRUD operations, completion toggling, and filtering
    for Task entities stored in memory.
    """

    def __init__(self) -> None:
        """Initialize the service with empty storage."""
        self._tasks: list[Task] = []
        self._tasks_by_id: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
    ) -> Task:
        """Create a new task and add it to the store.

        Args:
            title: Non-empty task title.
            description: Optional description text.
            priority: Task priority level.

        Returns:
            The newly created Task with auto-assigned ID.

        Raises:
            ValidationError: If title is empty or whitespace-only.
        """
        stripped_title = title.strip()
        if not stripped_title:
            raise ValidationError("Title cannot be empty.")

        task = Task(
            id=self._next_id,
            title=stripped_title,
            description=description,
            priority=priority,
            status=Status.PENDING,
            created_at=datetime.now(),
        )
        self._tasks.append(task)
        self._tasks_by_id[task.id] = task
        self._next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks in insertion order.

        Returns:
            List of all tasks, possibly empty.
        """
        return list(self._tasks)

    def get_by_id(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The task identifier.

        Returns:
            The matching Task, or None if not found.
        """
        return self._tasks_by_id.get(task_id)

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
        priority: Priority | None = None,
    ) -> Task:
        """Update fields of an existing task.

        Args:
            task_id: The task identifier.
            title: New title (if provided, must be non-empty).
            description: New description.
            priority: New priority level.

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
            ValidationError: If the new title is empty or whitespace-only.
        """
        task = self._tasks_by_id.get(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        if title is not None:
            stripped = title.strip()
            if not stripped:
                raise ValidationError("Title cannot be empty.")
            task.title = stripped

        if description is not None:
            task.description = description

        if priority is not None:
            task.priority = priority

        return task

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the store.

        Args:
            task_id: The task identifier.

        Returns:
            True if the task was successfully deleted.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self._tasks_by_id.get(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        self._tasks.remove(task)
        del self._tasks_by_id[task_id]
        return True

    def toggle_complete(self, task_id: int) -> Task:
        """Toggle a task's status between PENDING and COMPLETED.

        Args:
            task_id: The task identifier.

        Returns:
            The updated Task with toggled status.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self._tasks_by_id.get(task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        if task.status == Status.PENDING:
            task.status = Status.COMPLETED
        else:
            task.status = Status.PENDING

        return task

    def filter_by_status(self, status: Status) -> list[Task]:
        """Return tasks matching the given status.

        Args:
            status: The status to filter by.

        Returns:
            List of matching tasks, possibly empty.
        """
        return [t for t in self._tasks if t.status == status]

    def filter_by_priority(self, priority: Priority) -> list[Task]:
        """Return tasks matching the given priority.

        Args:
            priority: The priority to filter by.

        Returns:
            List of matching tasks, possibly empty.
        """
        return [t for t in self._tasks if t.priority == priority]
