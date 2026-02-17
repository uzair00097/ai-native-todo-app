# Implementation Plan: In-Memory Console To-Do Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

## Summary

Build a command-line to-do application in Python 3.13+ using in-memory storage. The application provides full CRUD operations (add, view, update, delete), completion toggling, and filtering through an interactive Rich-formatted menu. Architecture separates concerns into models, services, and CLI layers to support future phase evolution.

## Technical Context

**Language/Version**: Python 3.13+ (managed via UV package manager)
**Primary Dependencies**: Rich (CLI formatting), dataclasses (stdlib)
**Storage**: In-memory (Python list + dict); no persistence
**Testing**: pytest with pytest-cov for coverage measurement
**Target Platform**: Cross-platform terminal (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: All operations complete in <200ms (p95)
**Constraints**: In-memory only; single-user, single-session; ANSI terminal required
**Scale/Scope**: Single-user console app; up to 1000 tasks per session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| # | Principle | Gate | Status |
|---|-----------|------|--------|
| I | Incremental Complexity | Phase I is the foundation; no prior phase to break. Task model MUST include metadata fields for future AI inference (Phase III). | PASS |
| II | Production-Ready Code | Ruff linting, Black formatting, mypy strict, >80% test coverage, no bare `except`, no `print` in production code (use Rich console output). | PASS |
| III | Modern Best Practices | 100% type hint coverage (mypy strict), Google-style docstrings on all public functions, pinned dependency versions in pyproject.toml. | PASS |
| IV | Cloud-Native Architecture | Not applicable for Phase I console app. Constitution states "from the earliest feasible phase" — a single-user console app is not a deployed service. Performance gate (<200ms p95) still applies. | PASS (deferred) |
| V | AI-First Design | Task entity includes `created_at` timestamp and `priority` for future AI inference. `description` field provides context for NL parsing in Phase III. No AI endpoints required yet. | PASS |

**Quality Gates**:
- [x] Ruff passes with zero warnings
- [x] Black formatting applied
- [x] mypy strict passes with zero errors
- [x] pytest coverage >80% for business logic
- [x] No `print()` in production code (Rich Console only)
- [x] All public functions have Google-style docstrings

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── cli-contract.md  # CLI interface contract
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── todo_app/
│   ├── __init__.py      # Package init, version
│   ├── models.py        # Task dataclass, Priority/Status enums
│   ├── service.py       # TodoService class (business logic, in-memory store)
│   └── cli.py           # Rich-based CLI menu, input handlers, display
├── __main__.py          # Entry point: python -m todo_app

tests/
├── __init__.py
├── test_models.py       # Task creation, validation, defaults
├── test_service.py      # CRUD operations, filtering, edge cases
└── test_cli.py          # CLI menu flows (mocked input/output)

pyproject.toml           # UV project config, dependencies, tool configs
```

**Structure Decision**: Single project layout. The `src/todo_app/` package separates models (data), service (business logic), and cli (presentation). This three-layer separation enables Phase II to swap the CLI layer for a FastAPI layer while reusing models and service logic — satisfying Constitution Principle I (Incremental Complexity).

## Complexity Tracking

> No constitution violations detected. No complexity justifications required.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | — | — |
