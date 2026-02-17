"""SQLModel database models and Pydantic schemas."""

from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, field_validator
from sqlmodel import Field, SQLModel


class Priority(str, Enum):
    """Task priority levels."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(str, Enum):
    """Task completion status."""

    PENDING = "pending"
    COMPLETED = "completed"


class Task(SQLModel, table=True):
    """Database model for a to-do task.

    Attributes:
        id: Auto-assigned unique identifier.
        title: Task title (required, max 200 chars).
        description: Optional description text.
        priority: Task priority level.
        status: Task completion status.
        created_at: UTC timestamp of creation.
    """

    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: str = Field(default="")
    priority: str = Field(default=Priority.MEDIUM.value)
    status: str = Field(default=Status.PENDING.value)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )


class TaskCreate(BaseModel):
    """Schema for creating a new task.

    Attributes:
        title: Non-empty task title, max 200 characters.
        description: Optional description text.
        priority: Task priority level.
    """

    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        """Validate that title is not empty or whitespace-only."""
        stripped = v.strip()
        if not stripped:
            raise ValueError("Title cannot be empty.")
        if len(stripped) > 200:
            raise ValueError("Title must be 200 characters or fewer.")
        return stripped


class TaskUpdate(BaseModel):
    """Schema for updating an existing task.

    All fields are optional; at least one should be provided.

    Attributes:
        title: New title (if provided, must be non-empty).
        description: New description.
        priority: New priority level.
    """

    title: str | None = None
    description: str | None = None
    priority: Priority | None = None

    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str | None) -> str | None:
        """Validate that title is not empty or whitespace-only if provided."""
        if v is not None:
            stripped = v.strip()
            if not stripped:
                raise ValueError("Title cannot be empty.")
            if len(stripped) > 200:
                raise ValueError("Title must be 200 characters or fewer.")
            return stripped
        return v


class TaskResponse(BaseModel):
    """Schema for task API responses.

    Attributes:
        id: Task identifier.
        title: Task title.
        description: Task description.
        priority: Task priority.
        status: Task status.
        created_at: Creation timestamp.
    """

    id: int
    title: str
    description: str
    priority: str
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ErrorResponse(BaseModel):
    """Schema for error API responses.

    Attributes:
        detail: Human-readable error message.
    """

    detail: str
