# Data Model: In-Memory Console To-Do Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09
**Source**: [spec.md](./spec.md) Key Entities section

## Entities

### Priority (Enum)

Constrains task urgency to three valid levels.

| Value | Display | Sort Order |
|-------|---------|------------|
| LOW | low | 3 |
| MEDIUM | medium | 2 |
| HIGH | high | 1 |

**Validation rules**:
- Input MUST be case-insensitive (e.g., "High", "HIGH", "high" all resolve to HIGH)
- Invalid values MUST raise a validation error listing valid options

### Status (Enum)

Represents task completion state.

| Value | Display |
|-------|---------|
| PENDING | pending |
| COMPLETED | completed |

### Task (Entity)

Represents a single to-do item.

| Field | Type | Required | Default | Mutable | Notes |
|-------|------|----------|---------|---------|-------|
| id | int | Yes (auto) | Auto-increment from 1 | No | Unique identifier; never reused after deletion |
| title | str | Yes | — | Yes | Non-empty string; whitespace-only is invalid |
| description | str | No | "" (empty string) | Yes | Free-text; may be empty |
| priority | Priority | No | Priority.MEDIUM | Yes | One of: LOW, MEDIUM, HIGH |
| status | Status | No | Status.PENDING | Yes (via toggle) | Toggled between PENDING and COMPLETED |
| created_at | datetime | Yes (auto) | Current local time | No | Recorded at creation; immutable |

**Validation rules**:
- `title` MUST be a non-empty string after stripping whitespace
- `priority` MUST be a valid Priority enum value
- `status` MUST be a valid Status enum value
- `id` MUST be a positive integer, auto-assigned by the store
- `created_at` MUST be set automatically at creation time

**State transitions**:

```text
[Created] → status = PENDING
    │
    ▼
PENDING ⇄ COMPLETED  (toggle via mark_complete)
    │
    ▼
[Deleted] → removed from store (confirmation required)
```

### TaskCollection (Service/Store)

In-memory store managing Task lifecycle. Not a persisted entity.

**Operations**:

| Operation | Input | Output | Side Effect |
|-----------|-------|--------|-------------|
| add | title, description?, priority? | Task (with assigned id) | Appends to store, increments counter |
| get_all | — | list[Task] | None |
| get_by_id | id: int | Task or None | None |
| update | id: int, title?, description?, priority? | Task (updated) | Modifies existing task in-place |
| delete | id: int | bool (success) | Removes from store |
| toggle_complete | id: int | Task (toggled) | Flips status PENDING ⇄ COMPLETED |
| filter_by_status | status: Status | list[Task] | None |
| filter_by_priority | priority: Priority | list[Task] | None |

**Invariants**:
- ID counter MUST only increase; deleted IDs are never reused
- `get_by_id` MUST return None (not raise) for non-existent IDs
- `update` and `delete` on non-existent IDs MUST raise a TaskNotFoundError
- `add` with empty title MUST raise a ValidationError
- All operations MUST complete in O(n) or better where n = number of tasks

## Relationships

```text
TaskCollection 1──* Task
Task ──> Priority (enum field)
Task ──> Status (enum field)
```

## Future Phase Considerations (Constitution Principle I & V)

The data model is designed to support Phase II (persistence) and Phase III (AI):

- `created_at` timestamp enables temporal queries and AI inference
- `priority` enum supports future ML-based priority suggestion
- `description` free-text field supports natural language parsing
- The TaskCollection interface (add/get/update/delete/filter) maps directly to REST endpoints in Phase II
- Adding fields (e.g., `updated_at`, `tags`, `due_date`) in future phases will extend, not break, this model
