# Feature Specification: In-Memory Console To-Do Application

**Feature Branch**: `001-console-todo-app`
**Created**: 2026-02-09
**Status**: Draft
**Input**: User description: "Phase I: In-Memory Python Console To-Do Application — command-line todo app with CRUD operations, task filtering, priority management, formatted display"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Tasks (Priority: P1)

A user launches the console application and creates their first task by providing a title, optional description, and priority level. After adding the task, they view all tasks in a formatted table to confirm it was saved correctly.

**Why this priority**: Creating and viewing tasks is the fundamental capability. Without it, no other feature has value. This is the MVP slice.

**Independent Test**: Can be fully tested by adding a task and then listing all tasks. The added task MUST appear in the list with correct title, description, priority, and a default status of "pending."

**Acceptance Scenarios**:

1. **Given** the application is running with no tasks, **When** the user adds a task with title "Buy groceries", description "Milk, eggs, bread", and priority "high", **Then** the system confirms task creation and assigns a unique identifier.
2. **Given** one or more tasks exist, **When** the user requests to view all tasks, **Then** the system displays a formatted table showing each task's identifier, title, priority, status, and creation date.
3. **Given** the application is running, **When** the user adds a task with only a title (no description), **Then** the system creates the task with an empty description and default priority "medium."
4. **Given** the application is running, **When** the user attempts to add a task with an empty title, **Then** the system rejects the input and displays an error message.

---

### User Story 2 - Update and Delete Tasks (Priority: P2)

A user modifies an existing task's properties (title, description, priority) or removes a task they no longer need. Deletion requires confirmation to prevent accidental removal.

**Why this priority**: Editing and removing tasks is essential for ongoing task management. Without update/delete, users cannot correct mistakes or clean up completed work.

**Independent Test**: Can be tested by creating a task, updating its title, and verifying the change appears in the task list. For delete, create a task, confirm deletion, and verify it no longer appears.

**Acceptance Scenarios**:

1. **Given** a task with identifier 1 exists, **When** the user updates its title to "Buy organic groceries", **Then** the system confirms the update and the task list reflects the new title.
2. **Given** a task with identifier 1 exists, **When** the user updates its priority from "medium" to "high", **Then** the system confirms the update and the task list reflects the new priority.
3. **Given** a task with identifier 1 exists, **When** the user requests to delete it and confirms the deletion prompt, **Then** the system removes the task and it no longer appears in the task list.
4. **Given** a task with identifier 1 exists, **When** the user requests to delete it and declines the confirmation prompt, **Then** the task remains unchanged in the system.
5. **Given** no task with identifier 99 exists, **When** the user attempts to update or delete it, **Then** the system displays a "task not found" error.

---

### User Story 3 - Mark Complete and Filter Tasks (Priority: P3)

A user marks tasks as complete to track progress, and filters the task list to see only tasks matching a specific status or priority.

**Why this priority**: Completion tracking and filtering enhance usability but are not required for basic task management. They add productivity value once CRUD is solid.

**Independent Test**: Can be tested by creating tasks with different statuses and priorities, toggling completion, and filtering the view. Each filter MUST return only matching tasks.

**Acceptance Scenarios**:

1. **Given** a task with status "pending", **When** the user marks it as complete, **Then** the task's status changes to "completed" and the task list reflects the new status.
2. **Given** a task with status "completed", **When** the user toggles its status, **Then** the task reverts to "pending."
3. **Given** tasks with mixed statuses exist, **When** the user filters by status "completed", **Then** only completed tasks appear in the list.
4. **Given** tasks with mixed priorities exist, **When** the user filters by priority "high", **Then** only high-priority tasks appear in the list.
5. **Given** no tasks match the filter criteria, **When** the user applies a filter, **Then** the system displays a "no tasks found" message.

---

### User Story 4 - Interactive Menu Navigation (Priority: P4)

A user navigates the application through a clear, numbered menu system. The menu presents all available operations and gracefully handles invalid input.

**Why this priority**: The menu is the interface shell that ties all features together. It is lower priority because individual operations can be tested independently, but it is required for a complete user experience.

**Independent Test**: Can be tested by launching the app, selecting each menu option, and verifying the correct operation is invoked. Invalid menu selections MUST display a helpful error.

**Acceptance Scenarios**:

1. **Given** the application starts, **When** the main menu loads, **Then** the user sees numbered options for: Add Task, View Tasks, Update Task, Delete Task, Mark Complete, Filter Tasks, and Exit.
2. **Given** the main menu is displayed, **When** the user selects a valid option number, **Then** the corresponding operation is invoked.
3. **Given** the main menu is displayed, **When** the user enters an invalid option (e.g., a letter or out-of-range number), **Then** the system displays an error and re-shows the menu.
4. **Given** the user selects "Exit", **When** the exit is confirmed, **Then** the application terminates gracefully with a farewell message.

---

### Edge Cases

- What happens when the user tries to update or delete a task that does not exist? System MUST display a clear "task not found" error with the invalid identifier.
- What happens when the task list is empty and the user requests to view, filter, update, or delete? System MUST display an informative "no tasks yet" message rather than an empty table or crash.
- What happens when the user provides an invalid priority value (e.g., "urgent" instead of low/medium/high)? System MUST reject the input and display the valid options.
- What happens when the user enters non-numeric input where a task identifier is expected? System MUST display a validation error and re-prompt.
- What happens when the user adds many tasks (e.g., 1000+)? The table display MUST remain readable with consistent formatting.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to create a task with a title (required, non-empty string), description (optional string, defaults to empty), and priority (one of: low, medium, high; defaults to medium).
- **FR-002**: System MUST assign a unique, auto-incrementing integer identifier to each new task.
- **FR-003**: System MUST automatically record a creation timestamp when a task is created.
- **FR-004**: System MUST display all tasks in a formatted table showing: identifier, title, priority, status, and creation date.
- **FR-005**: System MUST allow users to update any combination of a task's title, description, and priority by its identifier.
- **FR-006**: System MUST require explicit user confirmation (yes/no prompt) before deleting a task.
- **FR-007**: System MUST allow users to toggle a task's status between "pending" and "completed."
- **FR-008**: System MUST support filtering the task list by status (pending/completed) and by priority (low/medium/high).
- **FR-009**: System MUST display clear, user-friendly error messages for all invalid inputs (empty title, invalid priority, non-existent task identifier, non-numeric input).
- **FR-010**: System MUST present an interactive menu with numbered options for all operations.
- **FR-011**: System MUST store all tasks in memory only; no data persists after the application exits.
- **FR-012**: System MUST allow the user to exit the application gracefully via a menu option.

### Key Entities

- **Task**: Represents a single to-do item. Attributes: unique integer identifier, title (non-empty string), description (string), priority (low/medium/high), status (pending/completed), creation timestamp.
- **TaskCollection**: The in-memory store holding all tasks. Supports add, retrieve, update, delete, and filter operations by status and priority.

### Assumptions

- This is a single-user, single-session console application. No multi-user, concurrency, or persistence requirements.
- Task identifiers are auto-incrementing integers starting from 1. Deleted identifiers are not reused within a session.
- The application runs in a terminal that supports ANSI formatting (Rich library compatibility).
- Priority values are case-insensitive during input but stored as lowercase.
- The creation timestamp uses the local system clock.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create a new task in under 30 seconds (from menu selection to confirmation message).
- **SC-002**: Users can view all tasks in a formatted, readable table within 1 second of requesting the list, regardless of task count up to 1000.
- **SC-003**: Users can update any task property and see the change reflected immediately in the next task listing.
- **SC-004**: Users can delete a task only after explicit confirmation; accidental deletion rate is zero (confirmation MUST be required).
- **SC-005**: Users can toggle task completion status and filter by status or priority in a single menu interaction each.
- **SC-006**: 100% of invalid inputs (empty titles, bad priorities, non-existent IDs, non-numeric input) produce a clear, actionable error message instead of a crash or silent failure.
- **SC-007**: All business logic achieves greater than 80% automated test coverage.
- **SC-008**: All code passes strict type checking with zero type errors.
