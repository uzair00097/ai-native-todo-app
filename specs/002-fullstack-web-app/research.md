# Research: Full-Stack Web To-Do Application

**Branch**: `002-fullstack-web-app` | **Date**: 2026-02-17
**Phase**: 0 — Outline & Research

## Research Tasks

No NEEDS CLARIFICATION items in the spec. Constitution Phase II standards define the tech stack explicitly. Research documents rationale and alternatives.

## Decisions

### 1. Backend Framework: FastAPI

**Decision**: FastAPI with async/await patterns.

**Rationale**: Constitution-specified. FastAPI provides automatic OpenAPI docs (FR-003), Pydantic validation (FR-005), async support, and type-safe request/response handling. It integrates naturally with SQLModel (same author, Pydantic-based).

**Alternatives considered**:
- Django REST: Heavier, more opinionated, slower for simple APIs
- Flask: No built-in validation or OpenAPI generation
- Litestar: Newer, less ecosystem support

### 2. ORM: SQLModel

**Decision**: SQLModel for type-safe database operations.

**Rationale**: Constitution-specified. SQLModel combines SQLAlchemy's ORM with Pydantic's validation in a single model class. This means the Task model serves as both database table and API schema, reducing duplication. Compatible with Alembic for migrations.

**Alternatives considered**:
- SQLAlchemy + Pydantic separately: More boilerplate, model duplication
- Tortoise ORM: Less mature, smaller ecosystem
- Raw SQL: No type safety, manual migrations

### 3. Database: Neon PostgreSQL

**Decision**: Neon PostgreSQL for production; local PostgreSQL via Docker for development.

**Rationale**: Constitution-specified. Neon provides serverless PostgreSQL with auto-scaling. For local development, a Docker Compose PostgreSQL service avoids requiring a Neon account to develop.

**Alternatives considered**:
- SQLite for dev: Schema differences from PostgreSQL can cause issues
- Supabase: Alternative serverless PostgreSQL but Neon is specified
- Local PostgreSQL install: Docker is more portable

### 4. Frontend Framework: Next.js 14+ with App Router

**Decision**: Next.js 14+ with TypeScript and App Router.

**Rationale**: Constitution-specified. App Router provides server components, layouts, and loading states out of the box. TypeScript strict mode satisfies Principle III.

**Alternatives considered**:
- Vite + React: No SSR, no file-based routing
- Remix: Similar features but smaller ecosystem
- SvelteKit: Different paradigm, not specified

### 5. Styling: Tailwind CSS

**Decision**: Tailwind CSS for responsive styling.

**Rationale**: Constitution-specified. Utility-first approach enables rapid UI development with consistent design. Responsive classes handle mobile-to-desktop (FR-008, SC-005).

**Alternatives considered**:
- CSS Modules: More verbose, harder responsive design
- shadcn/ui: Built on Tailwind, could be used for components but adds complexity
- Styled Components: Runtime CSS-in-JS, performance overhead

### 6. State Management: React Hooks (useState/useEffect)

**Decision**: React hooks for client-side state; no external state library.

**Rationale**: Constitution allows "React hooks or Zustand." For a single-entity CRUD app, useState + useEffect + fetch is sufficient. Adding Zustand would be over-engineering for one data type.

**Alternatives considered**:
- Zustand: Overkill for single-entity state
- Redux: Far too heavy for this scope
- TanStack Query: Good for data fetching but adds complexity; simple fetch is sufficient for Phase II

### 7. Validation: Pydantic (backend) + Zod (frontend)

**Decision**: Pydantic models for backend validation; Zod schemas for frontend validation.

**Rationale**: Constitution-specified. Pydantic integrates with FastAPI/SQLModel. Zod integrates with TypeScript for compile-time type inference.

**Alternatives considered**:
- Yup (frontend): Less TypeScript integration than Zod
- io-ts: More complex API than Zod
- Manual validation: Error-prone, no type inference

### 8. Migrations: Alembic

**Decision**: Alembic for database schema migrations.

**Rationale**: Constitution-specified. Alembic is the standard migration tool for SQLAlchemy/SQLModel. Supports auto-generation from model changes and rollback (FR-012, SC-009).

**Alternatives considered**:
- Raw SQL migrations: No auto-generation, error-prone
- yoyo-migrations: Less ecosystem support
- Django migrations: Requires Django

### 9. Testing: pytest + httpx (backend), Vitest (frontend)

**Decision**: pytest with httpx TestClient for backend API tests; Vitest with React Testing Library for frontend.

**Rationale**: Constitution-specified. httpx provides async test client for FastAPI. Vitest is fast and Vite-compatible for Next.js testing.

**Alternatives considered**:
- Jest (frontend): Slower than Vitest, less ESM support
- unittest (backend): More verbose than pytest
- Playwright/Cypress: E2E testing — not needed for Phase II unit/integration scope

### 10. Logging: Structured JSON

**Decision**: Python `logging` with JSON formatter for structured logs.

**Rationale**: Constitution Principle IV requires structured logging (JSON) from Phase II onward. Using stdlib `logging` with a JSON formatter keeps dependencies minimal.

**Alternatives considered**:
- structlog: More features but adds dependency
- loguru: Popular but non-standard logging API
- print statements: Violates constitution
