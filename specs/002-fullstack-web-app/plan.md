# Implementation Plan: Full-Stack Web To-Do Application

**Branch**: `002-fullstack-web-app` | **Date**: 2026-02-17 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-fullstack-web-app/spec.md`

## Summary

Build a full-stack web to-do application with a FastAPI backend, Next.js 14+ frontend, and Neon PostgreSQL database. The backend reuses Phase I's models and service logic, replacing the in-memory store with SQLModel/PostgreSQL persistence and exposing a RESTful API. The frontend provides a responsive Tailwind CSS interface for all task operations. Architecture follows a web application layout with separate backend and frontend projects.

## Technical Context

**Language/Version**: Python 3.13+ (backend), TypeScript 5+ (frontend)
**Primary Dependencies**: FastAPI, SQLModel, Alembic (backend); Next.js 14+, Tailwind CSS, Zod (frontend)
**Storage**: Neon PostgreSQL (production); local PostgreSQL via Docker (development)
**Testing**: pytest + httpx (backend); Vitest + React Testing Library (frontend)
**Target Platform**: Web browsers (modern Chrome, Firefox, Safari, Edge); API server on any host
**Project Type**: Web application (backend + frontend)
**Performance Goals**: API responses <200ms (p95); page load <2s; all operations <1s
**Constraints**: Single-user, no auth; CORS required; structured JSON logging; env-based config
**Scale/Scope**: Single-user web app; same task model as Phase I with persistence

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| # | Principle | Gate | Status |
|---|-----------|------|--------|
| I | Incremental Complexity | Phase II extends Phase I by replacing in-memory store with PostgreSQL and CLI with web UI. Phase I models and validation logic are reused. Phase I tests must still pass (service logic unchanged). | PASS |
| II | Production-Ready Code | Backend: Ruff + Black + mypy strict. Frontend: ESLint + Prettier + TypeScript strict. Both: >80% test coverage. No bare `except`/`catch`. No `console.log`/`print` in production. Secrets via `.env`. | PASS |
| III | Modern Best Practices | Python: 100% type hints, mypy strict, Google docstrings, Pydantic validation. TypeScript: strict mode, no `any`, JSDoc on public functions, Zod validation. Pinned deps. | PASS |
| IV | Cloud-Native Architecture | Stateless backend (state in PostgreSQL). Config via env vars. Health check endpoint (`/health`). Structured JSON logging. <200ms p95. CORS configured. | PASS |
| V | AI-First Design | Task entity retains `created_at`, `priority`, `description` for future AI inference. API supports structured input (JSON) that can be extended for NL parsing in Phase III. | PASS |

**Quality Gates**:
- [ ] Ruff passes with zero warnings (backend)
- [ ] Black formatting applied (backend)
- [ ] mypy strict passes with zero errors (backend)
- [ ] ESLint passes with zero warnings (frontend)
- [ ] Prettier formatting applied (frontend)
- [ ] TypeScript strict compiles with zero errors (frontend)
- [ ] pytest coverage >80% for backend business logic
- [ ] Vitest coverage >80% for frontend components
- [ ] No `print()`/`console.log()` in production code
- [ ] All public functions have docstrings (Google/JSDoc)
- [ ] Structured JSON logging configured

## Project Structure

### Documentation (this feature)

```text
specs/002-fullstack-web-app/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── api-contract.md  # REST API contract
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
backend/
├── src/
│   └── todo_api/
│       ├── __init__.py       # Package init
│       ├── main.py           # FastAPI app, CORS, lifespan
│       ├── config.py         # Settings from env vars
│       ├── database.py       # SQLModel engine, session
│       ├── models.py         # SQLModel Task, Pydantic schemas
│       ├── service.py        # TodoService (DB-backed)
│       └── router.py         # API route handlers
├── migrations/
│   ├── env.py                # Alembic config
│   └── versions/             # Migration scripts
├── tests/
│   ├── conftest.py           # Fixtures (test DB, client)
│   ├── test_models.py        # Schema validation tests
│   ├── test_service.py       # Service logic tests
│   └── test_router.py        # API endpoint tests
├── alembic.ini               # Alembic settings
├── pyproject.toml             # Backend deps and tools
└── .env.example              # Template for env vars

frontend/
├── src/
│   └── app/
│       ├── layout.tsx        # Root layout
│       ├── page.tsx          # Home page (task list)
│       └── globals.css       # Tailwind imports
├── src/
│   ├── components/
│   │   ├── TaskTable.tsx     # Task list table
│   │   ├── TaskForm.tsx      # Create/edit form
│   │   ├── TaskRow.tsx       # Single task row with actions
│   │   ├── FilterBar.tsx     # Status/priority filters
│   │   └── ConfirmDialog.tsx # Delete confirmation
│   ├── lib/
│   │   ├── api.ts            # API client functions
│   │   ├── types.ts          # TypeScript types (Task, etc.)
│   │   └── validation.ts     # Zod schemas
│   └── hooks/
│       └── useTasks.ts       # Task data fetching hook
├── tests/
│   ├── components/           # Component tests
│   └── lib/                  # Utility tests
├── package.json              # Frontend deps
├── tsconfig.json             # TypeScript config
├── tailwind.config.ts        # Tailwind config
├── next.config.ts            # Next.js config
└── vitest.config.ts          # Test config
```

**Structure Decision**: Web application layout with separate `backend/` and `frontend/` directories. The backend reuses Phase I's three-layer architecture (models/service/router replaces models/service/cli). The frontend follows Next.js 14 App Router conventions. This separation enables independent deployment — backend to any Python host, frontend to Vercel — satisfying Constitution Principle IV (Cloud-Native Architecture).

## Complexity Tracking

> No constitution violations detected. No complexity justifications required.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | — | — |
