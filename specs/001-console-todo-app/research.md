# Research: In-Memory Console To-Do Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09
**Phase**: 0 — Outline & Research

## Research Tasks

No NEEDS CLARIFICATION items exist in the Technical Context. The user provided explicit technology choices. Research below documents rationale and alternatives for each decision.

## Decisions

### 1. Language & Runtime: Python 3.13+ with UV

**Decision**: Python 3.13+ managed by UV package manager.

**Rationale**: User-specified. Python 3.13 provides improved error messages, performance enhancements, and full support for modern typing features (PEP 695 type parameter syntax). UV is a fast, Rust-based Python package manager that replaces pip + virtualenv with significantly faster dependency resolution.

**Alternatives considered**:
- Python 3.11/3.12 with pip: Viable but UV is faster and user-specified Python 3.13+
- Poetry: Heavier than UV, slower dependency resolution
- PDM: Similar to UV but less mature ecosystem

### 2. CLI Framework: Rich

**Decision**: Rich library for all console output formatting.

**Rationale**: User-specified. Rich provides high-quality table formatting, colored output, progress indicators, and markdown rendering out of the box. It handles ANSI escape code compatibility across terminals.

**Alternatives considered**:
- Typer + Click: Full CLI framework with argument parsing — overkill for a menu-driven app
- Textual: TUI framework — too heavy for simple menu interaction
- Plain print(): Does not satisfy constitution requirement for formatted output

### 3. Data Model: Python Dataclasses with Enums

**Decision**: Use `@dataclass` for Task entity, `enum.Enum` for Priority and Status.

**Rationale**: Dataclasses are stdlib, require no external dependency, provide type safety, and generate `__init__`, `__repr__`, `__eq__` automatically. Enums constrain priority and status to valid values at the type level.

**Alternatives considered**:
- Pydantic BaseModel: Provides validation but adds a dependency for simple in-memory models. Constitution mentions Pydantic for "external input boundaries" — CLI input validation can be handled at the CLI layer without Pydantic for Phase I
- NamedTuple: Immutable — would require replacement on update
- Plain dict: No type safety, violates constitution Principle III

### 4. Storage: In-Memory List

**Decision**: Python list within TodoService class, with dict-based ID lookup for O(1) access.

**Rationale**: User-specified in-memory storage. A list provides ordered storage; a supplementary dict maps ID → list index for O(1) retrieval. This is the simplest viable approach for a single-session app.

**Alternatives considered**:
- SQLite in-memory: Provides SQL querying but adds unnecessary complexity for Phase I
- Dict-only storage: Loses insertion order (though Python 3.7+ dicts are ordered, a list is more explicit)

### 5. Testing: pytest with pytest-cov

**Decision**: pytest as test runner, pytest-cov for coverage measurement.

**Rationale**: User-specified. pytest is the de facto Python testing standard. pytest-cov integrates coverage measurement directly into the test run. The >80% coverage target from the constitution will be enforced.

**Alternatives considered**:
- unittest: Stdlib but more verbose, less ergonomic
- nose2: Less actively maintained than pytest

### 6. Code Quality: Ruff + Black + mypy

**Decision**: Ruff for linting, Black for formatting, mypy in strict mode for type checking.

**Rationale**: User-specified. This combination covers all constitution quality gates. Ruff is fast (Rust-based) and replaces flake8 + isort. Black enforces consistent formatting. mypy strict enforces 100% type hint coverage.

**Alternatives considered**:
- flake8 + isort: Slower than Ruff, more configuration required
- pyright: Alternative type checker — mypy is user-specified
- ruff format: Could replace Black (Ruff includes a formatter) but user explicitly specified Black

### 7. Project Entry Point

**Decision**: `__main__.py` supporting `python -m todo_app` invocation.

**Rationale**: Standard Python convention for runnable packages. Also supports `uv run python -m todo_app` for UV-managed environments. A `[project.scripts]` entry in pyproject.toml will add a `todo` CLI command.

**Alternatives considered**:
- Standalone `main.py` at repo root: Works but doesn't follow package conventions
- Click/Typer CLI entry: Adds dependency overhead for a simple menu app

### 8. Architecture: Three-Layer Separation

**Decision**: Models (data) → Service (business logic) → CLI (presentation).

**Rationale**: Constitution Principle I (Incremental Complexity) requires Phase II to build on Phase I. Separating the CLI layer from business logic means Phase II can introduce a FastAPI layer that reuses the same models and service layer. This is the smallest viable architecture that supports phase evolution.

**Alternatives considered**:
- Single-file app: Simpler but violates reusability constraint and makes Phase II harder
- Full hexagonal/clean architecture: Over-engineered for a console app
- MVC pattern: Model-View-Controller maps well but the "controller" concept adds unnecessary abstraction for CLI
