"""Database engine and session management."""

from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from todo_api.config import settings

engine = create_engine(settings.database_url, echo=False)


def create_db_and_tables() -> None:
    """Create all database tables from SQLModel metadata."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """Yield a database session for dependency injection.

    Yields:
        A SQLModel session that auto-closes after use.
    """
    with Session(engine) as session:
        yield session
