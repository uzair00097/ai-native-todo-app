# Feature Specification: Full-Stack Web To-Do Application

**Feature Branch**: `002-fullstack-web-app`
**Created**: 2026-02-17
**Status**: Draft
**Input**: User description: "Phase II: Full-Stack Web Application - FastAPI backend + Next.js frontend + Neon PostgreSQL, as defined in the constitution Phase II standards"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - View and Create Tasks via Web Interface (Priority: P1)

A user opens the web application in their browser and sees all existing tasks in a table. They can create a new task by filling out a form with title, optional description, and priority. The new task appears in the list immediately after submission and persists across browser refreshes and server restarts.

**Why this priority**: Viewing and creating tasks is the core value. Without persistent read/write, the web app has no purpose. This is the MVP slice — a working API + database + minimal frontend.

**Independent Test**: Create a task via the web form, refresh the browser, and confirm the task still appears. Restart the server and confirm the task persists.

**Acceptance Scenarios**:

1. **Given** the web app is loaded with no tasks, **When** the user views the task list, **Then** the system displays an empty state message inviting them to create their first task.
2. **Given** the web app is loaded, **When** the user fills in a title "Buy groceries", description "Milk, eggs", priority "high" and submits, **Then** the task appears in the list with a unique identifier, status "pending", and creation date.
3. **Given** a task was created, **When** the user refreshes the browser, **Then** the task is still visible (data persisted to the database).
4. **Given** the form is displayed, **When** the user submits with an empty title, **Then** the form displays a validation error without submitting.
5. **Given** the form is displayed, **When** the user submits with only a title (no description), **Then** the task is created with an empty description and default priority "medium."

---

### User Story 2 - Update and Delete Tasks via Web Interface (Priority: P2)

A user edits an existing task's title, description, or priority directly from the task list. They can also delete a task with a confirmation step to prevent accidental removal. All changes persist to the database.

**Why this priority**: Editing and deleting complete the CRUD lifecycle. Without these, users cannot manage tasks after creation.

**Independent Test**: Create a task, edit its title via the UI, confirm the change persists after refresh. Delete a task with confirmation, confirm it no longer appears.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** the user clicks edit and changes the title to "Buy organic groceries", **Then** the updated title appears in the list and persists after refresh.
2. **Given** a task exists, **When** the user clicks edit and changes the priority from "medium" to "high", **Then** the updated priority is reflected in the list.
3. **Given** a task exists, **When** the user clicks delete and confirms, **Then** the task is removed from the list and no longer exists in the database.
4. **Given** a task exists, **When** the user clicks delete and cancels, **Then** the task remains unchanged.
5. **Given** a task does not exist (e.g., deleted in another tab), **When** the user tries to update or delete it, **Then** the system displays a "task not found" error.

---

### User Story 3 - Toggle Completion and Filter Tasks (Priority: P3)

A user marks tasks as complete or incomplete by clicking a toggle. They can filter the displayed task list by status (pending/completed) or priority (low/medium/high) to focus on relevant tasks.

**Why this priority**: Completion tracking and filtering enhance productivity but require CRUD to be working first.

**Independent Test**: Create tasks with different priorities, toggle one to completed, filter by "completed" — only the toggled task appears. Filter by "high" priority — only high-priority tasks appear.

**Acceptance Scenarios**:

1. **Given** a pending task exists, **When** the user clicks the completion toggle, **Then** the task status changes to "completed" and the UI reflects this immediately.
2. **Given** a completed task exists, **When** the user clicks the completion toggle, **Then** the task reverts to "pending."
3. **Given** tasks with mixed statuses, **When** the user filters by "completed", **Then** only completed tasks are shown.
4. **Given** tasks with mixed priorities, **When** the user filters by "high", **Then** only high-priority tasks are shown.
5. **Given** no tasks match the active filter, **When** the filter is applied, **Then** the system displays "No tasks match the filter."

---

### User Story 4 - REST API for Task Management (Priority: P4)

External clients (or the frontend) interact with tasks through a well-documented REST API. The API provides endpoints for all CRUD operations, status toggling, and filtered listing. Responses use consistent JSON structure with proper HTTP status codes.

**Why this priority**: The API is the backbone that the frontend consumes. While it could be P1 from an architecture perspective, it is listed as P4 because it is exercised through the frontend stories above. It must be built first but is tested through the UI stories.

**Independent Test**: Use API documentation (auto-generated) to send requests for create, read, update, delete, toggle, and filter. Each returns correct HTTP status codes and JSON responses.

**Acceptance Scenarios**:

1. **Given** the API is running, **When** a POST request creates a task with valid data, **Then** the API returns 201 with the created task including an assigned identifier.
2. **Given** tasks exist, **When** a GET request retrieves all tasks, **Then** the API returns 200 with a JSON list of tasks.
3. **Given** a task exists, **When** a PATCH request updates its title, **Then** the API returns 200 with the updated task.
4. **Given** a task exists, **When** a DELETE request removes it, **Then** the API returns 204 and subsequent GET returns 404 for that identifier.
5. **Given** a task exists, **When** a PATCH request toggles its completion status, **Then** the API returns 200 with the toggled task.
6. **Given** tasks exist, **When** a GET request includes status or priority query parameters, **Then** the API returns only matching tasks.
7. **Given** a non-existent task identifier, **When** any operation targets it, **Then** the API returns 404 with a descriptive error body.
8. **Given** invalid input data, **When** a create or update request is sent, **Then** the API returns 422 with validation error details.

---

### Edge Cases

- What happens when the database is unreachable? The API MUST return a 503 error with a clear message; the frontend MUST display a user-friendly connection error.
- What happens when two users edit the same task simultaneously? The last write wins; no optimistic locking is required for Phase II.
- What happens when the user submits a task with a title exceeding 200 characters? The system MUST reject it with a validation error.
- What happens when the user applies a filter and then creates a new task? The new task MUST appear in the list if it matches the active filter, or the filter MUST reset to show all tasks.
- What happens when the frontend loses connection mid-operation? The frontend MUST display an error and allow retry without data loss in the form.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST persist all task data to a database; tasks survive server restarts and browser refreshes.
- **FR-002**: System MUST provide a REST API with endpoints for create, read (single and list), update, delete, toggle completion, and filtered listing of tasks.
- **FR-003**: System MUST auto-generate interactive API documentation accessible via a browser endpoint.
- **FR-004**: System MUST provide a web-based user interface for all task operations (create, view, update, delete, toggle, filter).
- **FR-005**: System MUST validate all input on both the frontend (before submission) and backend (before database write).
- **FR-006**: System MUST return consistent JSON error responses with descriptive messages and appropriate HTTP status codes (201, 200, 204, 400, 404, 422, 500, 503).
- **FR-007**: System MUST support filtering the task list by status and by priority via both the API and the frontend.
- **FR-008**: System MUST display tasks in a responsive table that adapts to different screen sizes.
- **FR-009**: System MUST provide immediate UI feedback for all user actions (loading states, success confirmations, error messages).
- **FR-010**: System MUST enforce a maximum title length of 200 characters.
- **FR-011**: System MUST maintain backward compatibility with Phase I data model (same fields: id, title, description, priority, status, created_at).
- **FR-012**: System MUST support database schema migrations for future field additions without data loss.

### Key Entities

- **Task**: Persistent to-do item. Attributes: unique integer identifier (auto-assigned), title (required, non-empty, max 200 chars), description (optional string), priority (low/medium/high), status (pending/completed), creation timestamp (auto-assigned). Same fields as Phase I but stored in a database.
- **TaskCollection**: The persistent store of all tasks. Supports the same operations as Phase I (add, retrieve, update, delete, toggle, filter) but backed by a database.

### Assumptions

- This is a single-user application; no authentication or multi-user support is required in Phase II.
- The application will be deployed to a cloud platform (Vercel for frontend, any host for backend) but local development must work without cloud access.
- The database will be a hosted PostgreSQL instance (Neon) but local development may use a local PostgreSQL or SQLite fallback.
- The Phase I service layer logic (validation rules, business logic) is reused in the backend; the CLI layer is not used.
- CORS is configured to allow the frontend origin to call the backend API.
- No real-time updates (WebSockets) are required; standard request-response is sufficient.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create a task via the web interface in under 15 seconds (from clicking "add" to seeing it in the list).
- **SC-002**: Task data persists across browser refreshes and server restarts with zero data loss.
- **SC-003**: All API endpoints return responses in under 1 second under normal load.
- **SC-004**: 100% of invalid inputs produce clear, user-facing error messages on both frontend and backend without crashes.
- **SC-005**: The web interface is usable on screens from 375px (mobile) to 1920px (desktop) wide.
- **SC-006**: API documentation is auto-generated and accessible without additional tooling.
- **SC-007**: All business logic achieves greater than 80% automated test coverage across backend and frontend.
- **SC-008**: All code passes strict type checking with zero type errors (mypy for Python, TypeScript strict for frontend).
- **SC-009**: Database schema changes are managed through versioned migrations that can be applied and rolled back.
