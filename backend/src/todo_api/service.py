"""Business logic for task management."""

from sqlmodel import Session, select

from todo_api.models import (
    Priority,
    Status,
    Task,
    TaskCreate,
    TaskUpdate,
)


class TaskNotFoundError(Exception):
    """Raised when a task with the given ID does not exist."""


class TodoService:
    """Database-backed task management service.

    Args:
        session: SQLModel database session.
    """

    def __init__(self, session: Session) -> None:
        """Initialize the service with a database session."""
        self.session = session

    def create_task(self, data: TaskCreate) -> Task:
        """Create a new task and persist it to the database.

        Args:
            data: Validated task creation data.

        Returns:
            The newly created Task with auto-assigned ID.
        """
        task = Task(
            title=data.title,
            description=data.description,
            priority=data.priority.value,
        )
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def get_all_tasks(
        self,
        status: Status | None = None,
        priority: Priority | None = None,
    ) -> list[Task]:
        """Return all tasks, optionally filtered by status and/or priority.

        Args:
            status: Filter by status if provided.
            priority: Filter by priority if provided.

        Returns:
            List of matching tasks.
        """
        statement = select(Task)
        if status is not None:
            statement = statement.where(Task.status == status.value)
        if priority is not None:
            statement = statement.where(Task.priority == priority.value)
        statement = statement.order_by(Task.id)  # type: ignore[arg-type]
        return list(self.session.exec(statement).all())

    def get_by_id(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The task identifier.

        Returns:
            The matching Task, or None if not found.
        """
        return self.session.get(Task, task_id)

    def update_task(self, task_id: int, data: TaskUpdate) -> Task:
        """Update fields of an existing task.

        Args:
            task_id: The task identifier.
            data: Validated update data (partial).

        Returns:
            The updated Task.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.session.get(Task, task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        if data.title is not None:
            task.title = data.title
        if data.description is not None:
            task.description = data.description
        if data.priority is not None:
            task.priority = data.priority.value

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the database.

        Args:
            task_id: The task identifier.

        Returns:
            True if the task was deleted.

        Raises:
            TaskNotFoundError: If no task with the given ID exists.
        """
        task = self.session.get(Task, task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        self.session.delete(task)
        self.session.commit()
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
        task = self.session.get(Task, task_id)
        if task is None:
            raise TaskNotFoundError(f"Task #{task_id} not found.")

        if task.status == Status.PENDING.value:
            task.status = Status.COMPLETED.value
        else:
            task.status = Status.PENDING.value

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task
