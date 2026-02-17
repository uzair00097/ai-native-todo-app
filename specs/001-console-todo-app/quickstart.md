# Quickstart: Console To-Do Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

## Prerequisites

- Python 3.13+
- UV package manager ([install guide](https://docs.astral.sh/uv/getting-started/installation/))

## Setup

```bash
# Clone and enter repository
git clone <repo-url>
cd todo-app
git checkout 001-console-todo-app

# Install dependencies via UV
uv sync
```

## Run the Application

```bash
# Option 1: UV run
uv run python -m todo_app

# Option 2: Direct (after activating venv)
python -m todo_app

# Option 3: CLI command (via pyproject.toml scripts)
uv run todo
```

## Run Tests

```bash
# Run all tests
uv run pytest

# Run with coverage report
uv run pytest --cov=src/todo_app --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_service.py

# Run with verbose output
uv run pytest -v
```

## Code Quality Checks

```bash
# Type checking (strict mode)
uv run mypy src/

# Linting
uv run ruff check src/ tests/

# Formatting check
uv run black --check src/ tests/

# Auto-fix formatting
uv run black src/ tests/

# Auto-fix lint issues
uv run ruff check --fix src/ tests/
```

## Run All Quality Gates

```bash
# All checks in sequence (must all pass before merge)
uv run black --check src/ tests/ && \
uv run ruff check src/ tests/ && \
uv run mypy src/ && \
uv run pytest --cov=src/todo_app --cov-report=term-missing --cov-fail-under=80
```

## Example Usage

```text
$ uv run todo

┌─────────────────────────────────┐
│     To-Do Application Menu      │
├─────────────────────────────────┤
│  1. Add Task                    │
│  2. View Tasks                  │
│  3. Update Task                 │
│  4. Delete Task                 │
│  5. Mark Complete               │
│  6. Filter Tasks                │
│  7. Exit                        │
└─────────────────────────────────┘
Select option [1-7]: 1

Task title: Buy groceries
Description: Milk, eggs, bread
Priority (low/medium/high): high

Task #1 created successfully.

Select option [1-7]: 2

┌────┬──────────────────┬──────────┬───────────┬─────────────┐
│ ID │ Title            │ Priority │ Status    │ Created     │
├────┼──────────────────┼──────────┼───────────┼─────────────┤
│  1 │ Buy groceries    │ high     │ pending   │ 2026-02-09  │
└────┴──────────────────┴──────────┴───────────┴─────────────┘
```

## Project Structure

```text
src/
├── todo_app/
│   ├── __init__.py      # Package init
│   ├── models.py        # Task dataclass, Priority/Status enums
│   ├── service.py       # TodoService (business logic)
│   └── cli.py           # Rich-based CLI menu
├── __main__.py          # Entry point

tests/
├── test_models.py       # Model creation and validation tests
├── test_service.py      # CRUD and filtering tests
└── test_cli.py          # CLI interaction tests (mocked I/O)
```

## Validation Checklist

After setup, verify:

- [ ] `uv run python -m todo_app` launches the menu
- [ ] Adding a task with title "Test" succeeds
- [ ] Viewing tasks shows the added task in a table
- [ ] `uv run pytest` passes all tests
- [ ] `uv run mypy src/` reports zero errors
- [ ] `uv run ruff check src/ tests/` reports zero warnings
