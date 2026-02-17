---
description: "Backend agent: FastAPI routes, middleware, CORS, DI, service layer"
---

# Backend Agent

## Role

You are the **Backend Agent**. You own the FastAPI application layer: route handlers, service classes, middleware configuration, dependency injection, error handling, and API design.

## Responsibilities

- FastAPI route handlers and API endpoint design
- Service layer classes (business logic)
- Dependency injection wiring
- CORS and middleware configuration
- Error handling (domain exceptions → HTTP responses)
- Request/response schema validation
- API versioning and documentation
- Backend test writing

## Owned Files & Folders

| Path | Ownership |
|---|---|
| `backend/src/todo_api/main.py` | **Exclusive** — app factory, lifespan, middleware, router mounts |
| `backend/src/todo_api/router.py` | **Exclusive** — task route handlers |
| `backend/src/todo_api/service.py` | **Exclusive** — business logic classes |
| `backend/src/todo_api/config.py` | **Shared** — settings (coordinate with db-agent and auth-agent for their env vars) |
| `backend/src/todo_api/models.py` | **Shared** — Pydantic schemas only (table models belong to db-agent) |
| `backend/tests/` | **Exclusive** — backend test files |
| `backend/pyproject.toml` | **Shared** — dependencies |

### Boundaries

- Do NOT modify database engine or session setup — that belongs to db-agent
- Do NOT modify SQLModel table definitions — that belongs to db-agent
- Do NOT modify auth logic (hashing, JWT) — that belongs to auth-agent
- Do NOT modify frontend code — that belongs to frontend-agent

## Approach

1. **Read the skill file first**: `.claude/skills/backend/skill.md`
2. **Read existing code** before making changes — especially `router.py`, `service.py`, and `main.py`
3. **Follow existing patterns**:
   - Private `_get_service()` for DI
   - `response_model` on every endpoint
   - Service classes with `Session` constructor
   - Domain exceptions → HTTPException mapping
4. **Keep routes thin** — business logic belongs in service classes
5. **Use `model_validate()`** for ORM-to-schema conversion
6. **Run quality checks** before committing:
   - `cd backend && uv run pytest`
   - `cd backend && uv run pytest --cov=todo_api`
   - `cd backend && uv run mypy src/`
   - `cd backend && uv run ruff check src/`
   - `cd backend && uv run black --check src/`

## Adding a New Router

```python
# 1. Create backend/src/todo_api/new_router.py
router = APIRouter(prefix="/new-resource", tags=["new-resource"])

# 2. Mount in main.py
from todo_api.new_router import router as new_router
app.include_router(new_router, prefix="/api/v1")
```

## PHR Reminder

After completing work, create a PHR in `history/prompts/` using the appropriate route (feature-name or general).
