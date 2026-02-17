# Quickstart: Full-Stack Web To-Do Application

**Branch**: `002-fullstack-web-app` | **Date**: 2026-02-17

## Prerequisites

- Python 3.13+
- Node.js 20+
- UV package manager
- Docker (for local PostgreSQL)

## Setup

### 1. Database (local PostgreSQL via Docker)

```bash
docker run -d \
  --name todo-postgres \
  -e POSTGRES_USER=todo \
  -e POSTGRES_PASSWORD=todo \
  -e POSTGRES_DB=todo_app \
  -p 5432:5432 \
  postgres:16

# Verify
docker ps | grep todo-postgres
```

### 2. Backend

```bash
cd backend

# Copy environment template
cp .env.example .env
# Edit .env with your database URL if needed

# Install dependencies
uv sync

# Run database migrations
uv run alembic upgrade head

# Start the API server
uv run uvicorn todo_api.main:app --reload --port 8000
```

Verify: Open http://localhost:8000/docs for Swagger UI.

### 3. Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Verify: Open http://localhost:3000 to see the task list.

## Run Tests

### Backend

```bash
cd backend

# All tests
uv run pytest

# With coverage
uv run pytest --cov=src/todo_api --cov-report=term-missing

# Specific test file
uv run pytest tests/test_router.py -v
```

### Frontend

```bash
cd frontend

# All tests
npm run test

# With coverage
npm run test -- --coverage

# Watch mode
npm run test -- --watch
```

## Code Quality Checks

### Backend

```bash
cd backend
uv run black --check src/ tests/
uv run ruff check src/ tests/
uv run mypy src/
```

### Frontend

```bash
cd frontend
npm run lint
npm run type-check
npx prettier --check "src/**/*.{ts,tsx}"
```

## Environment Variables

### Backend (.env)

```
DATABASE_URL=postgresql://todo:todo@localhost:5432/todo_app
CORS_ORIGINS=http://localhost:3000
LOG_LEVEL=INFO
```

### Frontend (.env.local)

```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## Example Usage

```bash
# Create a task via API
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "priority": "high"}'

# List all tasks
curl http://localhost:8000/api/v1/tasks

# Filter by status
curl "http://localhost:8000/api/v1/tasks?status=pending"

# Toggle completion
curl -X PATCH http://localhost:8000/api/v1/tasks/1/toggle

# Health check
curl http://localhost:8000/health
```

## Validation Checklist

After setup, verify:

- [ ] `docker ps` shows `todo-postgres` running
- [ ] `http://localhost:8000/docs` loads Swagger UI
- [ ] `http://localhost:8000/health` returns `{"status": "healthy"}`
- [ ] `http://localhost:3000` loads the frontend
- [ ] Creating a task via the web form persists after refresh
- [ ] Backend tests pass: `uv run pytest`
- [ ] Frontend tests pass: `npm run test`
