# Tasks: In-Memory Console To-Do Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/cli-contract.md

**Tests**: Included — spec requires >80% test coverage (SC-007) and constitution mandates it.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization, dependency configuration, and directory scaffolding

- [x] T001 Initialize UV project with `uv init` and configure `pyproject.toml` with Python 3.13+ requirement, project metadata, and `[project.scripts]` entry `todo = "todo_app.cli:main"`
- [x] T002 Add dependencies to `pyproject.toml`: `rich` (runtime), `pytest`, `pytest-cov`, `mypy`, `ruff`, `black` (dev)
- [x] T003 [P] Create source directory structure: `src/todo_app/__init__.py`, `src/todo_app/models.py`, `src/todo_app/service.py`, `src/todo_app/cli.py`
- [x] T004 [P] Create test directory structure: `tests/__init__.py`, `tests/test_models.py`, `tests/test_service.py`, `tests/test_cli.py`
- [x] T005 [P] Create entry point at `src/__main__.py` that imports and calls `todo_app.cli:main`
- [x] T006 [P] Configure tool settings in `pyproject.toml`: mypy strict mode, ruff rules, black line-length, pytest testpaths and coverage settings
- [x] T007 Run `uv sync` and verify all dependencies install successfully

**Checkpoint**: Project scaffolding complete. `uv run python -m todo_app` should import without errors (may show empty output).

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data types shared by ALL user stories. MUST complete before any story work begins.

**CRITICAL**: No user story work can begin until this phase is complete.

- [x] T008 Implement `Priority` enum (LOW, MEDIUM, HIGH) with display string values in `src/todo_app/models.py`
- [x] T009 Implement `Status` enum (PENDING, COMPLETED) with display string values in `src/todo_app/models.py`
- [x] T010 Implement `Task` dataclass with fields (id: int, title: str, description: str, priority: Priority, status: Status, created_at: datetime) and defaults (description="", priority=Priority.MEDIUM, status=Status.PENDING) in `src/todo_app/models.py`
- [x] T011 Implement custom exceptions `TaskNotFoundError` and `ValidationError` in `src/todo_app/models.py`
- [x] T012 Implement `TodoService.__init__` with empty task list, ID-to-task dict, and auto-increment counter in `src/todo_app/service.py`
- [x] T013 [P] Write unit tests for Task creation, defaults, and enum validation in `tests/test_models.py`
- [x] T014 Run `uv run mypy src/` to verify foundational types pass strict type checking

**Checkpoint**: Foundation ready — `Task`, `Priority`, `Status`, and `TodoService` skeleton exist. User story implementation can now begin.

---

## Phase 3: User Story 1 — Add and View Tasks (Priority: P1) MVP

**Goal**: Users can create tasks and view all tasks in a formatted table.

**Independent Test**: Add a task with title/description/priority, then list all tasks. The added task MUST appear with correct values and status "pending."

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T015 [P] [US1] Write tests for `TodoService.add_task()` in `tests/test_service.py`: valid task creation, auto-incrementing ID, default priority/description, empty title rejection (ValidationError), whitespace-only title rejection
- [x] T016 [P] [US1] Write tests for `TodoService.get_all_tasks()` in `tests/test_service.py`: empty list returns [], multiple tasks returned in insertion order
- [x] T017 [P] [US1] Write tests for `TodoService.get_by_id()` in `tests/test_service.py`: existing ID returns Task, non-existent ID returns None

### Implementation for User Story 1

- [x] T018 [US1] Implement `TodoService.add_task(title, description?, priority?)` in `src/todo_app/service.py`: validate title non-empty, assign auto-increment ID, set created_at, append to store, return Task
- [x] T019 [US1] Implement `TodoService.get_all_tasks()` returning `list[Task]` in `src/todo_app/service.py`
- [x] T020 [US1] Implement `TodoService.get_by_id(id)` returning `Task | None` in `src/todo_app/service.py`
- [x] T021 [US1] Implement `_display_tasks_table(tasks: list[Task])` helper in `src/todo_app/cli.py` using Rich Table with columns: ID, Title, Priority (color-coded), Status (color-coded), Created
- [x] T022 [US1] Implement `_handle_add_task(service)` in `src/todo_app/cli.py`: prompt for title, description, priority; validate input; call service.add_task(); display confirmation
- [x] T023 [US1] Implement `_handle_view_tasks(service)` in `src/todo_app/cli.py`: call service.get_all_tasks(); display table or "No tasks yet" message
- [x] T024 [US1] Verify US1 tests pass with `uv run pytest tests/test_service.py -k "add or get_all or get_by_id" -v`

**Checkpoint**: User Story 1 fully functional. Can add and view tasks independently.

---

## Phase 4: User Story 2 — Update and Delete Tasks (Priority: P2)

**Goal**: Users can modify task properties and remove tasks with confirmation.

**Independent Test**: Create a task, update its title, verify change in list. Create a task, delete with confirmation, verify removal.

### Tests for User Story 2

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T025 [P] [US2] Write tests for `TodoService.update_task()` in `tests/test_service.py`: update title only, update priority only, update multiple fields, non-existent ID raises TaskNotFoundError, invalid priority raises ValidationError
- [x] T026 [P] [US2] Write tests for `TodoService.delete_task()` in `tests/test_service.py`: successful deletion returns True, non-existent ID raises TaskNotFoundError, deleted task not in get_all, ID not reused after deletion

### Implementation for User Story 2

- [x] T027 [US2] Implement `TodoService.update_task(id, title?, description?, priority?)` in `src/todo_app/service.py`: find by ID, update provided fields, validate non-empty title if provided, return updated Task
- [x] T028 [US2] Implement `TodoService.delete_task(id)` in `src/todo_app/service.py`: find by ID, remove from store and dict, return True
- [x] T029 [US2] Implement `_handle_update_task(service)` in `src/todo_app/cli.py`: prompt for task ID, then new title/description/priority (Enter to skip), call service.update_task(), display confirmation or error
- [x] T030 [US2] Implement `_handle_delete_task(service)` in `src/todo_app/cli.py`: prompt for task ID, display task details, prompt for yes/no confirmation, call service.delete_task() on "yes", display result
- [x] T031 [US2] Verify US2 tests pass with `uv run pytest tests/test_service.py -k "update or delete" -v`

**Checkpoint**: User Stories 1 AND 2 both work independently. Can add, view, update, and delete tasks.

---

## Phase 5: User Story 3 — Mark Complete and Filter Tasks (Priority: P3)

**Goal**: Users can toggle task completion status and filter the task list by status or priority.

**Independent Test**: Create tasks with different priorities, toggle completion, filter by status "completed" and priority "high." Each filter returns only matching tasks.

### Tests for User Story 3

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T032 [P] [US3] Write tests for `TodoService.toggle_complete()` in `tests/test_service.py`: pending→completed, completed→pending, non-existent ID raises TaskNotFoundError
- [x] T033 [P] [US3] Write tests for `TodoService.filter_by_status()` in `tests/test_service.py`: returns only matching status, empty result for no matches
- [x] T034 [P] [US3] Write tests for `TodoService.filter_by_priority()` in `tests/test_service.py`: returns only matching priority, empty result for no matches

### Implementation for User Story 3

- [x] T035 [US3] Implement `TodoService.toggle_complete(id)` in `src/todo_app/service.py`: find by ID, flip status PENDING⇄COMPLETED, return updated Task
- [x] T036 [US3] Implement `TodoService.filter_by_status(status)` returning `list[Task]` in `src/todo_app/service.py`
- [x] T037 [US3] Implement `TodoService.filter_by_priority(priority)` returning `list[Task]` in `src/todo_app/service.py`
- [x] T038 [US3] Implement `_handle_mark_complete(service)` in `src/todo_app/cli.py`: prompt for task ID, call service.toggle_complete(), display result message
- [x] T039 [US3] Implement `_handle_filter_tasks(service)` in `src/todo_app/cli.py`: prompt for filter type (status/priority), prompt for value, call appropriate service filter, display filtered table or "No tasks match" message
- [x] T040 [US3] Verify US3 tests pass with `uv run pytest tests/test_service.py -k "toggle or filter" -v`

**Checkpoint**: User Stories 1, 2, AND 3 all work independently. Full CRUD + filtering operational.

---

## Phase 6: User Story 4 — Interactive Menu Navigation (Priority: P4)

**Goal**: Users navigate all operations through a numbered menu with input validation and graceful error handling.

**Independent Test**: Launch app, verify menu displays 7 options, select each option, verify correct handler invoked, enter invalid input, verify error and re-prompt.

### Tests for User Story 4

- [x] T041 [P] [US4] Write tests for menu display and option routing in `tests/test_cli.py`: mock Rich Console and input, verify menu shows 7 options, verify each selection calls correct handler, verify invalid input shows error
- [x] T042 [P] [US4] Write tests for input validation helpers in `tests/test_cli.py`: non-numeric ID input shows error, empty title shows error, invalid priority shows error

### Implementation for User Story 4

- [x] T043 [US4] Implement `_display_menu()` in `src/todo_app/cli.py`: Rich-formatted menu panel with 7 numbered options per cli-contract.md
- [x] T044 [US4] Implement `main()` function in `src/todo_app/cli.py`: main loop displaying menu, reading user choice, dispatching to handler functions, handling KeyboardInterrupt for graceful exit, catching unexpected exceptions
- [x] T045 [US4] Implement input validation helper `_read_task_id(prompt)` in `src/todo_app/cli.py`: prompt user, validate numeric input, return int or display error and return None
- [x] T046 [US4] Implement input validation helper `_read_priority(prompt, allow_empty)` in `src/todo_app/cli.py`: prompt user, validate against Priority enum (case-insensitive), return Priority or None
- [x] T047 [US4] Update `src/__main__.py` to import and call `main()` from `todo_app.cli`
- [x] T048 [US4] Verify US4 tests pass with `uv run pytest tests/test_cli.py -v`

**Checkpoint**: All user stories functional. Full interactive console application operational via `uv run python -m todo_app`.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Quality gates, documentation, and final validation

- [x] T049 [P] Add Google-style docstrings to all public functions in `src/todo_app/models.py`
- [x] T050 [P] Add Google-style docstrings to all public functions in `src/todo_app/service.py`
- [x] T051 [P] Add Google-style docstrings to all public functions in `src/todo_app/cli.py`
- [x] T052 Run `uv run black src/ tests/` to format all code
- [x] T053 Run `uv run ruff check src/ tests/` and fix any warnings to achieve zero warnings
- [x] T054 Run `uv run mypy src/` in strict mode and fix any type errors to achieve zero errors
- [x] T055 Run `uv run pytest --cov=src/todo_app --cov-report=term-missing --cov-fail-under=80` and verify >80% coverage
- [x] T056 Run full quality gate sequence: `black --check && ruff check && mypy && pytest --cov-fail-under=80`
- [x] T057 Validate quickstart.md by running through each step in `specs/001-console-todo-app/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion — BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational phase completion
- **User Story 2 (Phase 4)**: Depends on Foundational phase completion (may start after or in parallel with US1 if staffed)
- **User Story 3 (Phase 5)**: Depends on Foundational phase completion (may start after or in parallel with US1/US2 if staffed)
- **User Story 4 (Phase 6)**: Depends on US1, US2, and US3 completion (menu wires all handlers together)
- **Polish (Phase 7)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational — No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational — Reuses `get_by_id` from US1 service methods (but those are in Foundational/US1; if built sequentially, US1 first is recommended)
- **User Story 3 (P3)**: Can start after Foundational — Independent of US1/US2
- **User Story 4 (P4)**: Depends on US1+US2+US3 — Integrates all handlers into menu loop

### Within Each User Story

- Tests MUST be written and FAIL before implementation
- Service methods before CLI handlers
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- T003, T004, T005, T006 can run in parallel (different files)
- T013 can run in parallel with other foundational tasks (different file)
- T015, T016, T017 can run in parallel (different test functions, same file but independent)
- T025, T026 can run in parallel
- T032, T033, T034 can run in parallel
- T041, T042 can run in parallel
- T049, T050, T051 can run in parallel (different files)
- US1, US2, US3 can run in parallel if multiple developers are available

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write tests for TodoService.add_task() in tests/test_service.py"
Task: "Write tests for TodoService.get_all_tasks() in tests/test_service.py"
Task: "Write tests for TodoService.get_by_id() in tests/test_service.py"

# After tests fail, implement service methods:
Task: "Implement TodoService.add_task() in src/todo_app/service.py"
Task: "Implement TodoService.get_all_tasks() in src/todo_app/service.py"
Task: "Implement TodoService.get_by_id() in src/todo_app/service.py"

# Then implement CLI handlers (sequential, same file):
Task: "Implement _display_tasks_table() in src/todo_app/cli.py"
Task: "Implement _handle_add_task() in src/todo_app/cli.py"
Task: "Implement _handle_view_tasks() in src/todo_app/cli.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL — blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Full app!
6. Polish phase → Quality gates pass → Ready for merge

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. All complete → Developer A: User Story 4 (integrates all)
4. Team: Polish phase

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (TDD: Red → Green → Refactor)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Constitution quality gates enforced in Phase 7 (T052–T056)
