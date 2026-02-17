# Data Model: Full-Stack Web To-Do Application

**Branch**: `002-fullstack-web-app` | **Date**: 2026-02-17
**Source**: [spec.md](./spec.md) Key Entities section

## Entities

### Priority (Enum)

Constrains task urgency to three valid levels. Identical to Phase I.

| Value | Display | Sort Order |
|-------|---------|------------|
| low | low | 3 |
| medium | medium | 2 |
| high | high | 1 |

**Validation rules**:
- Input MUST be case-insensitive
- Invalid values MUST return 422 with valid options listed

### Status (Enum)

Represents task completion state. Identical to Phase I.

| Value | Display |
|-------|---------|
| pending | pending |
| completed | completed |

### Task (Database Entity)

Persistent to-do item stored in PostgreSQL. Same fields as Phase I with database backing.

| Field | Type | Required | Default | Mutable | DB Column | Notes |
|-------|------|----------|---------|---------|-----------|-------|
| id | int | Yes (auto) | Auto-increment | No | PRIMARY KEY, SERIAL | Unique identifier; never reused |
| title | str | Yes | — | Yes | VARCHAR(200), NOT NULL | Non-empty, max 200 chars |
| description | str | No | "" | Yes | TEXT, DEFAULT '' | Free-text |
| priority | Priority | No | medium | Yes | VARCHAR(10), DEFAULT 'medium' | Enum: low, medium, high |
| status | Status | No | pending | Yes (via toggle) | VARCHAR(10), DEFAULT 'pending' | Enum: pending, completed |
| created_at | datetime | Yes (auto) | Current UTC time | No | TIMESTAMP WITH TIME ZONE, DEFAULT NOW() | Recorded at creation |

**Validation rules**:
- `title` MUST be non-empty after stripping whitespace, max 200 characters
- `priority` MUST be a valid Priority enum value
- `status` MUST be a valid Status enum value
- `id` is auto-assigned by the database
- `created_at` is set by the database default

**Backward compatibility with Phase I**: All six fields match Phase I exactly. The only changes are storage (PostgreSQL vs in-memory) and `created_at` using UTC instead of local time.

## API Schemas (Pydantic)

### TaskCreate (Request Body — POST)

| Field | Type | Required | Default |
|-------|------|----------|---------|
| title | str | Yes | — |
| description | str | No | "" |
| priority | Priority | No | medium |

### TaskUpdate (Request Body — PATCH)

| Field | Type | Required | Default |
|-------|------|----------|---------|
| title | str | No | null (skip) |
| description | str | No | null (skip) |
| priority | Priority | No | null (skip) |

All fields optional; at least one must be provided.

### TaskResponse (Response Body)

All six Task fields serialized as JSON. `created_at` formatted as ISO 8601 string.

### ErrorResponse (Error Body)

| Field | Type | Notes |
|-------|------|-------|
| detail | str | Human-readable error message |

## Database Table

```sql
CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority VARCHAR(10) NOT NULL DEFAULT 'medium',
    status VARCHAR(10) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

## Relationships

```text
Database: tasks table (single table, no joins)
API: TaskCreate → Task → TaskResponse
     TaskUpdate → Task → TaskResponse
```

## Future Phase Considerations

- Phase III may add `updated_at`, `tags`, `due_date`, `ai_context` columns — handled via Alembic migrations
- The single-table design is intentionally simple; Phase III can add related tables (chat_history, suggestions) without breaking this schema
