"""Data models for the to-do application."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class Priority(Enum):
    """Task priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(Enum):
    """Task completion status."""

    PENDING = "pending"
    COMPLETED = "completed"


class TaskNotFoundError(Exception):
    """Raised when a task with the given ID does not exist."""


class ValidationError(Exception):
    """Raised when input validation fails."""


@dataclass
class Task:
    """Represents a single to-do item.

    Args:
        id: Unique identifier, auto-assigned by the store.
        title: Non-empty task title.
        description: Optional free-text description.
        priority: Task priority level.
        status: Task completion status.
        created_at: Timestamp of task creation.
    """

    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: Status = Status.PENDING
    created_at: datetime = field(default_factory=datetime.now)
