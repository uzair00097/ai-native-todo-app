"""API route handlers for task endpoints."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session

from todo_api.database import get_session
from todo_api.models import (
    Priority,
    Status,
    TaskCreate,
    TaskResponse,
    TaskUpdate,
)
from todo_api.service import TaskNotFoundError, TodoService

router = APIRouter(prefix="/tasks", tags=["tasks"])


def _get_service(session: Session = Depends(get_session)) -> TodoService:
    """Dependency that provides a TodoService instance."""
    return TodoService(session)


@router.post("", response_model=TaskResponse, status_code=201)
def create_task(
    data: TaskCreate,
    service: TodoService = Depends(_get_service),
) -> TaskResponse:
    """Create a new task.

    Args:
        data: Task creation payload.
        service: Injected TodoService.

    Returns:
        The created task.
    """
    task = service.create_task(data)
    return TaskResponse.model_validate(task)


@router.get("", response_model=list[TaskResponse])
def list_tasks(
    status: Status | None = Query(default=None),
    priority: Priority | None = Query(default=None),
    service: TodoService = Depends(_get_service),
) -> list[TaskResponse]:
    """List all tasks with optional filters.

    Args:
        status: Filter by status.
        priority: Filter by priority.
        service: Injected TodoService.

    Returns:
        List of matching tasks.
    """
    tasks = service.get_all_tasks(status=status, priority=priority)
    return [TaskResponse.model_validate(t) for t in tasks]


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    service: TodoService = Depends(_get_service),
) -> TaskResponse:
    """Get a single task by ID.

    Args:
        task_id: The task identifier.
        service: Injected TodoService.

    Returns:
        The matching task.

    Raises:
        HTTPException: 404 if task not found.
    """
    task = service.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task #{task_id} not found.")
    return TaskResponse.model_validate(task)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    data: TaskUpdate,
    service: TodoService = Depends(_get_service),
) -> TaskResponse:
    """Update an existing task.

    Args:
        task_id: The task identifier.
        data: Partial update payload.
        service: Injected TodoService.

    Returns:
        The updated task.

    Raises:
        HTTPException: 404 if task not found.
    """
    try:
        task = service.update_task(task_id, data)
    except TaskNotFoundError:
        raise HTTPException(status_code=404, detail=f"Task #{task_id} not found.")
    return TaskResponse.model_validate(task)


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    service: TodoService = Depends(_get_service),
) -> None:
    """Delete a task.

    Args:
        task_id: The task identifier.
        service: Injected TodoService.

    Raises:
        HTTPException: 404 if task not found.
    """
    try:
        service.delete_task(task_id)
    except TaskNotFoundError:
        raise HTTPException(status_code=404, detail=f"Task #{task_id} not found.")


@router.patch("/{task_id}/toggle", response_model=TaskResponse)
def toggle_task(
    task_id: int,
    service: TodoService = Depends(_get_service),
) -> TaskResponse:
    """Toggle a task's completion status.

    Args:
        task_id: The task identifier.
        service: Injected TodoService.

    Returns:
        The task with toggled status.

    Raises:
        HTTPException: 404 if task not found.
    """
    try:
        task = service.toggle_complete(task_id)
    except TaskNotFoundError:
        raise HTTPException(status_code=404, detail=f"Task #{task_id} not found.")
    return TaskResponse.model_validate(task)
