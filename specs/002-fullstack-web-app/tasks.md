# Tasks: Full-Stack Web To-Do Application

**Input**: Design documents from `/specs/002-fullstack-web-app/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/api-contract.md, quickstart.md

**Tests**: Included — spec requires >80% test coverage (SC-007) and constitution mandates it.

**Organization**: Tasks grouped by user story. US4 (REST API) is built as part of the foundational phase since the frontend stories depend on it.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize backend and frontend projects, dependencies, configuration

- [x] T001 Create `backend/` directory and initialize UV project with `uv init` in `backend/`, configure `backend/pyproject.toml` with Python 3.13+ and project metadata
- [x] T002 Add backend dependencies to `backend/pyproject.toml`: `fastapi`, `uvicorn[standard]`, `sqlmodel`, `alembic`, `psycopg2-binary`, `python-dotenv` (runtime); `pytest`, `pytest-cov`, `httpx`, `mypy`, `ruff`, `black` (dev)
- [x] T003 [P] Create backend source structure: `backend/src/todo_api/__init__.py`, `backend/src/todo_api/main.py`, `backend/src/todo_api/config.py`, `backend/src/todo_api/database.py`, `backend/src/todo_api/models.py`, `backend/src/todo_api/service.py`, `backend/src/todo_api/router.py`
- [x] T004 [P] Create backend test structure: `backend/tests/__init__.py`, `backend/tests/conftest.py`, `backend/tests/test_models.py`, `backend/tests/test_service.py`, `backend/tests/test_router.py`
- [x] T005 [P] Create `backend/.env.example` with `DATABASE_URL`, `CORS_ORIGINS`, `LOG_LEVEL` variables
- [x] T006 [P] Configure backend tool settings in `backend/pyproject.toml`: mypy strict, ruff rules, black line-length, pytest testpaths, coverage settings
- [x] T007 Run `uv sync` in `backend/` and verify all dependencies install
- [x] T008 Create frontend project with `npx create-next-app@latest frontend` using TypeScript, Tailwind CSS, App Router, ESLint
- [x] T009 Add frontend dev dependencies: `vitest`, `@testing-library/react`, `@testing-library/jest-dom`, `@vitejs/plugin-react`, `jsdom`, `zod`
- [x] T010 [P] Create frontend source structure: `frontend/src/components/`, `frontend/src/lib/`, `frontend/src/hooks/`
- [x] T011 [P] Create `frontend/.env.local` with `NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1`
- [x] T012 [P] Configure `frontend/vitest.config.ts` with React plugin, jsdom environment, and coverage settings
- [x] T013 [P] Update `.gitignore` to add Node.js patterns (`node_modules/`, `.next/`, `.env.local`)

**Checkpoint**: Both projects scaffold complete. `uv sync` and `npm install` succeed.

---

## Phase 2: Foundational (Blocking Prerequisites + US4 API)

**Purpose**: Database, config, models, service, and full REST API — everything the frontend depends on.

**CRITICAL**: No frontend story work can begin until this phase is complete.

### Infrastructure

- [x] T014 Implement `backend/src/todo_api/config.py`: Settings class loading `DATABASE_URL`, `CORS_ORIGINS`, `LOG_LEVEL` from environment variables using `pydantic-settings` or `python-dotenv`
- [x] T015 Implement `backend/src/todo_api/database.py`: SQLModel engine creation from `DATABASE_URL`, `get_session` dependency yielding async-compatible sessions
- [ ] T016 Initialize Alembic in `backend/`: run `alembic init migrations`, configure `backend/alembic.ini` and `backend/migrations/env.py` to use SQLModel metadata and `DATABASE_URL` from config *(deferred — tables auto-created via lifespan)*
- [x] T017 Implement structured JSON logging configuration in `backend/src/todo_api/main.py`

### Models & Service (US4 foundation)

- [x] T018 [US4] Implement `Task` SQLModel table model in `backend/src/todo_api/models.py` with fields: id (int, primary key), title (str, max_length=200), description (str, default=""), priority (str, default="medium"), status (str, default="pending"), created_at (datetime, server_default=now)
- [x] T019 [US4] Implement Pydantic schemas in `backend/src/todo_api/models.py`: `TaskCreate` (title required, description optional, priority optional), `TaskUpdate` (all optional), `TaskResponse` (all fields), `ErrorResponse` (detail str)
- [ ] T020 [US4] Create Alembic migration for tasks table: `alembic revision --autogenerate -m "create tasks table"` *(deferred — tables auto-created via lifespan)*
- [x] T021 [US4] Implement `TodoService` in `backend/src/todo_api/service.py` with methods: `create_task`, `get_all_tasks` (with optional status/priority filters), `get_by_id`, `update_task`, `delete_task`, `toggle_complete` — all using SQLModel sessions
- [x] T022 [US4] Implement API router in `backend/src/todo_api/router.py` with endpoints per api-contract.md: `POST /tasks` (201), `GET /tasks` (200, with query filters), `GET /tasks/{id}` (200/404), `PATCH /tasks/{id}` (200/404/422), `DELETE /tasks/{id}` (204/404), `PATCH /tasks/{id}/toggle` (200/404)
- [x] T023 [US4] Implement FastAPI app in `backend/src/todo_api/main.py`: create app, include router with `/api/v1` prefix, configure CORS middleware, add `/health` endpoint with DB connectivity check, add lifespan for DB setup
- [x] T024 [US4] Write backend tests in `backend/tests/conftest.py`: test database fixture (SQLite in-memory), test client fixture using httpx AsyncClient
- [x] T025 [P] [US4] Write model validation tests in `backend/tests/test_models.py`: TaskCreate with valid/invalid data, TaskUpdate partial fields, schema serialization
- [x] T026 [P] [US4] Write service tests in `backend/tests/test_service.py`: create, get_all, get_by_id, update, delete, toggle, filter_by_status, filter_by_priority, not-found errors, validation errors
- [x] T027 [US4] Write API endpoint tests in `backend/tests/test_router.py`: all endpoints per api-contract.md with expected status codes and response shapes
- [x] T028 [US4] Verify all backend tests pass: `uv run pytest -v` and `uv run mypy src/`

**Checkpoint**: Full REST API operational. `http://localhost:8000/docs` shows Swagger UI. All endpoints work via curl per quickstart.md.

---

## Phase 3: User Story 1 — View and Create Tasks via Web (Priority: P1) MVP

**Goal**: Users see a task list and create new tasks through a web form with persistence.

**Independent Test**: Create a task via web form, refresh browser, task still appears.

### Frontend Types & API Client

- [x] T029 [US1] Implement TypeScript types in `frontend/src/lib/types.ts`: `Task`, `TaskCreate`, `Priority`, `Status` interfaces matching API response shapes
- [x] T030 [US1] Implement Zod validation schemas in `frontend/src/lib/validation.ts`: `taskCreateSchema` validating title (required, 1-200 chars), description (optional), priority (enum)
- [x] T031 [US1] Implement API client functions in `frontend/src/lib/api.ts`: `fetchTasks()`, `createTask(data)` using `fetch` against `NEXT_PUBLIC_API_URL`

### Frontend Components

- [x] T032 [US1] Implement `TaskTable` component in `frontend/src/components/TaskTable.tsx`: displays tasks in a responsive table with columns ID, Title, Priority (color-coded), Status (color-coded), Created; shows empty state message when no tasks
- [x] T033 [US1] Implement `TaskForm` component in `frontend/src/components/TaskForm.tsx`: form with title (required), description (optional), priority (select: low/medium/high), submit button; Zod validation on submit; loading state and error display
- [x] T034 [US1] Implement `useTasks` hook in `frontend/src/hooks/useTasks.ts`: fetches tasks on mount, provides `tasks`, `loading`, `error`, `addTask`, `refreshTasks` state/actions
- [x] T035 [US1] Implement home page in `frontend/src/app/page.tsx`: compose `TaskForm` and `TaskTable` using `useTasks` hook; add task refreshes list
- [x] T036 [US1] Update `frontend/src/app/layout.tsx` with app title "To-Do Application" and base Tailwind styling
- [x] T037 [US1] Write component tests in `frontend/tests/components/TaskTable.test.tsx` and `frontend/tests/components/TaskForm.test.tsx`: render with/without tasks, form validation, submit behavior

**Checkpoint**: Users can create and view tasks. Data persists across refresh.

---

## Phase 4: User Story 2 — Update and Delete Tasks via Web (Priority: P2)

**Goal**: Users edit task properties and delete tasks with confirmation.

**Independent Test**: Edit a task title, refresh, change persists. Delete with confirmation, task gone.

- [x] T038 [US2] Add `updateTask(id, data)` and `deleteTask(id)` to `frontend/src/lib/api.ts`
- [x] T039 [US2] Implement `TaskRow` component *(implemented inline as `TaskRow` in `TaskTable.tsx` with Delete button and toggle checkbox)*
- [x] T040 [US2] Implement `ConfirmDialog` component in `frontend/src/components/ConfirmDialog.tsx`: modal overlay with message, Confirm and Cancel buttons
- [x] T041 [US2] Add `updateTask` and `deleteTask` actions to `useTasks` hook in `frontend/src/hooks/useTasks.ts`
- [x] T042 [US2] Update `TaskTable` to use `TaskRow` for each row, passing edit/delete handlers from `useTasks`
- [x] T043 [US2] Write tests for `ConfirmDialog` in `frontend/tests/components/ConfirmDialog.test.tsx`

**Checkpoint**: Full CRUD via web UI. Edit and delete work with confirmation.

---

## Phase 5: User Story 3 — Toggle Completion and Filter Tasks (Priority: P3)

**Goal**: Users toggle task completion and filter by status or priority.

**Independent Test**: Toggle a task to completed, filter by "completed" — only toggled task shows.

- [x] T044 [US3] Add `toggleTask(id)` to `frontend/src/lib/api.ts`
- [x] T045 [US3] Implement `FilterBar` component in `frontend/src/components/FilterBar.tsx`: dropdown or button group for status (all/pending/completed) and priority (all/low/medium/high); emits selected filter values
- [x] T046 [US3] Add toggle and filter functionality to `useTasks` hook in `frontend/src/hooks/useTasks.ts`: `toggleTask` action, `filterStatus`/`filterPriority` state, filtered `fetchTasks` call with query params
- [x] T047 [US3] Update `TaskRow` to include a completion toggle (checkbox or button) that calls `toggleTask`
- [x] T048 [US3] Update `frontend/src/app/page.tsx` to include `FilterBar` above `TaskTable`, wire filter state to `useTasks`
- [x] T049 [US3] Write tests for `FilterBar` and toggle behavior in `frontend/tests/components/FilterBar.test.tsx`

**Checkpoint**: All user stories functional. Full CRUD + toggle + filter via web UI.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Quality gates, documentation, final validation

- [x] T050 [P] Add Google-style docstrings to all public functions in `backend/src/todo_api/`
- [ ] T051 [P] Add JSDoc comments to all exported functions/components in `frontend/src/`
- [x] T052 Run `uv run black backend/src/ backend/tests/` to format backend code
- [x] T053 Run `uv run ruff check backend/src/ backend/tests/` and fix any warnings
- [x] T054 Run `uv run mypy backend/src/` in strict mode and fix type errors
- [ ] T055 Run `npx prettier --write "frontend/src/**/*.{ts,tsx}"` to format frontend code
- [x] T056 Run `npm run lint` in `frontend/` and fix any ESLint warnings
- [x] T057 Run `npx tsc --noEmit` in `frontend/` to verify TypeScript strict
- [x] T058 Run `uv run pytest --cov=src/todo_api --cov-report=term-missing --cov-fail-under=80` in `backend/`
- [x] T059 Run `npm run test -- --coverage` in `frontend/` and verify >80% coverage *(19 tests pass)*
- [ ] T060 Verify `/health` endpoint returns `{"status": "healthy", "database": "connected"}`
- [ ] T061 Validate quickstart.md by running through each step in `specs/002-fullstack-web-app/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational + US4 API (Phase 2)**: Depends on Setup — BLOCKS all frontend stories
- **US1 View/Create (Phase 3)**: Depends on Phase 2 completion
- **US2 Update/Delete (Phase 4)**: Depends on US1 (extends TaskTable and useTasks)
- **US3 Toggle/Filter (Phase 5)**: Depends on US1 (extends TaskTable and useTasks)
- **Polish (Phase 6)**: Depends on all stories complete

### User Story Dependencies

- **US4 (API)**: Built in Phase 2 as foundation — all frontend stories depend on it
- **US1 (P1)**: First frontend story — creates base components (TaskTable, TaskForm, useTasks)
- **US2 (P2)**: Extends US1 components (adds TaskRow, edit/delete to useTasks)
- **US3 (P3)**: Extends US1 components (adds FilterBar, toggle to useTasks)
- **US2 and US3** are independent of each other but both extend US1

### Parallel Opportunities

- T003, T004, T005, T006 can run in parallel (different files)
- T010, T011, T012, T013 can run in parallel (different files)
- T025, T026 can run in parallel (different test files)
- T050, T051 can run in parallel (backend vs frontend)
- Backend setup (T001-T007) and frontend setup (T008-T013) can overlap

---

## Implementation Strategy

### MVP First (US1 Only)

1. Complete Phase 1: Setup (both projects)
2. Complete Phase 2: Foundational + API
3. Complete Phase 3: US1 (view + create via web)
4. **STOP and VALIDATE**: Task persists across browser refresh
5. Demo if ready

### Incremental Delivery

1. Setup + Foundational + API → Backend fully operational
2. Add US1 → View and create tasks via web (MVP!)
3. Add US2 → Edit and delete tasks
4. Add US3 → Toggle completion and filter
5. Polish → Quality gates pass → Ready for merge

## Notes

- Backend (Phase 2) builds the complete API before any frontend work
- Frontend phases are sequential because US2/US3 extend US1's components
- The `useTasks` hook is the central state management — each story adds to it
- Docker PostgreSQL is required for backend dev; frontend can develop against the running API
