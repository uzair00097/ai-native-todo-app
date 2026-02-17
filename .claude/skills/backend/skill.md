# Backend Skill — FastAPI Application Runbook

## Overview

This skill covers the FastAPI backend: routing, service layer, dependency injection, middleware, error handling, and configuration. All patterns reference the existing codebase in `backend/src/todo_api/`.

## Tech Stack

| Tool | Purpose |
|---|---|
| FastAPI | Web framework |
| Uvicorn | ASGI server |
| SQLModel | ORM + validation |
| Pydantic | Request/response schemas |
| python-dotenv | Environment config |

## Project Structure

```
backend/src/todo_api/
├── main.py      # App factory, lifespan, middleware, router mount
├── config.py    # Settings from environment variables
├── database.py  # Engine creation, session generator
├── models.py    # SQLModel tables + Pydantic schemas
├── service.py   # Business logic (TodoService)
└── router.py    # API endpoints with DI
```

## Router Pattern

From `backend/src/todo_api/router.py`:

```python
router = APIRouter(prefix="/tasks", tags=["tasks"])

def _get_service(session: Session = Depends(get_session)) -> TodoService:
    return TodoService(session)

@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(data: TaskCreate, svc: TodoService = Depends(_get_service)):
    task = svc.create_task(data)
    return TaskResponse.model_validate(task)
```

Key conventions:
- Private `_get_service()` function for DI
- `response_model` on every endpoint
- Explicit `status_code` for creates (201)
- `model_validate()` for ORM-to-schema conversion

## Service Layer Pattern

From `backend/src/todo_api/service.py`:

```python
class TodoService:
    def __init__(self, session: Session):
        self._session = session

    def create_task(self, data: TaskCreate) -> Task:
        task = Task(**data.model_dump())
        self._session.add(task)
        self._session.commit()
        self._session.refresh(task)
        return task
```

Rules:
- All business logic lives in service classes, not in route handlers
- Services receive a `Session` via constructor
- Custom domain exceptions (e.g., `TaskNotFoundError`) for business rules
- Route handlers catch domain exceptions and raise `HTTPException`

## Dependency Injection

FastAPI's `Depends()` chain:
1. `get_session()` → yields a SQLModel `Session`
2. `_get_service(session)` → creates service with session
3. Route handler receives the service

To add a new dependency (e.g., current user):
```python
def _get_service(
    session: Session = Depends(get_session),
    user: User = Depends(get_current_user),  # future auth
) -> TodoService:
    return TodoService(session, user)
```

## Error Handling

From `backend/src/todo_api/service.py` and `router.py`:

```python
# Domain exception (service.py)
class TaskNotFoundError(Exception):
    pass

# HTTP mapping (router.py)
try:
    task = svc.get_by_id(task_id)
except TaskNotFoundError:
    raise HTTPException(status_code=404, detail="Task not found")
```

Pattern:
- Service raises domain exceptions
- Router maps domain exceptions to HTTP responses
- Use `detail` field for error messages (frontend reads this)

## CORS Configuration

From `backend/src/todo_api/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

`cors_origins` is parsed from comma-separated `CORS_ORIGINS` env var in `config.py`.

## Logging

JSON structured logging configured in `main.py`:

```python
logging.basicConfig(level=settings.log_level, format="%(message)s")
```

Use `logger = logging.getLogger(__name__)` in each module.

## Adding a New Feature

1. **Models**: Add table model + schemas in `models.py`
2. **Service**: Add service class or methods in `service.py`
3. **Router**: Create new router file or extend existing, mount in `main.py`
4. **Tests**: Add tests in `backend/tests/`
5. **Config**: Add any new env vars to `config.py` and `.env.example`

When creating a new router:
```python
# backend/src/todo_api/new_router.py
router = APIRouter(prefix="/new-resource", tags=["new-resource"])

# backend/src/todo_api/main.py
from todo_api.new_router import router as new_router
app.include_router(new_router, prefix="/api/v1")
```

## Quality Checks

Before committing backend changes:
1. `cd backend && uv run pytest` — all tests pass
2. `cd backend && uv run pytest --cov=todo_api` — check coverage
3. `cd backend && uv run mypy src/` — no type errors
4. `cd backend && uv run ruff check src/` — no lint issues
5. `cd backend && uv run black --check src/` — formatting OK
6. Manual test: `cd backend && uv run uvicorn todo_api.main:app --reload` then check `/health` and `/docs`
