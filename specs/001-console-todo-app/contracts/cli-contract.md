# CLI Interface Contract: Console To-Do Application

**Branch**: `001-console-todo-app` | **Date**: 2026-02-09

## Overview

This document defines the CLI interface contract for the console to-do application. Since Phase I is a menu-driven console app (not a REST API), the contract defines the interactive menu operations, their inputs, outputs, and error responses.

## Entry Point

```text
Command: python -m todo_app
         uv run python -m todo_app
         todo  (via pyproject.toml [project.scripts])

Output:  Main menu displayed via Rich Console
Exit:    Menu option "Exit" or Ctrl+C (graceful shutdown)
```

## Main Menu Contract

```text
┌─────────────────────────────────┐
│     To-Do Application Menu      │
├─────────────────────────────────┤
│  1. Add Task                    │
│  2. View Tasks                  │
│  3. Update Task                 │
│  4. Delete Task                 │
│  5. Mark Complete               │
│  6. Filter Tasks                │
│  7. Exit                        │
└─────────────────────────────────┘
Select option [1-7]:
```

**Input**: Integer 1-7
**Invalid input**: Error message + re-display menu

## Operation Contracts

### 1. Add Task

**Flow**:
```text
Prompt: "Task title: "        → str (required, non-empty)
Prompt: "Description: "       → str (optional, press Enter to skip)
Prompt: "Priority (low/medium/high): " → str (optional, defaults to "medium")
```

**Success output**: "Task #{id} created successfully."
**Error outputs**:
- Empty title: "Error: Title cannot be empty."
- Invalid priority: "Error: Invalid priority. Choose from: low, medium, high."

### 2. View Tasks

**Flow**: No input required.

**Success output**: Rich-formatted table:
```text
┌────┬──────────────────┬──────────┬───────────┬─────────────┐
│ ID │ Title            │ Priority │ Status    │ Created     │
├────┼──────────────────┼──────────┼───────────┼─────────────┤
│  1 │ Buy groceries    │ high     │ pending   │ 2026-02-09  │
│  2 │ Write report     │ medium   │ completed │ 2026-02-09  │
└────┴──────────────────┴──────────┴───────────┴─────────────┘
```

**Color coding**:
- Priority: high = red, medium = yellow, low = green
- Status: pending = yellow, completed = green

**Empty state**: "No tasks yet. Add your first task!"

### 3. Update Task

**Flow**:
```text
Prompt: "Task ID to update: "         → int (required)
Prompt: "New title (Enter to skip): " → str (optional)
Prompt: "New description (Enter to skip): " → str (optional)
Prompt: "New priority (Enter to skip): "    → str (optional)
```

**Success output**: "Task #{id} updated successfully."
**Error outputs**:
- Non-numeric ID: "Error: Please enter a valid number."
- Non-existent ID: "Error: Task #{id} not found."
- Invalid priority: "Error: Invalid priority. Choose from: low, medium, high."

### 4. Delete Task

**Flow**:
```text
Prompt: "Task ID to delete: "              → int (required)
Display: Task details (title, priority)
Prompt: "Delete task #{id}? (yes/no): "    → str (must be "yes" to proceed)
```

**Success output**: "Task #{id} deleted."
**Cancelled output**: "Deletion cancelled."
**Error outputs**:
- Non-numeric ID: "Error: Please enter a valid number."
- Non-existent ID: "Error: Task #{id} not found."

### 5. Mark Complete

**Flow**:
```text
Prompt: "Task ID to toggle: " → int (required)
```

**Success output (marked complete)**: "Task #{id} marked as completed."
**Success output (marked pending)**: "Task #{id} marked as pending."
**Error outputs**:
- Non-numeric ID: "Error: Please enter a valid number."
- Non-existent ID: "Error: Task #{id} not found."

### 6. Filter Tasks

**Flow**:
```text
Prompt: "Filter by (status/priority): " → str (required)

If "status":
  Prompt: "Status (pending/completed): " → str (required)

If "priority":
  Prompt: "Priority (low/medium/high): " → str (required)
```

**Success output**: Filtered Rich table (same format as View Tasks)
**Empty result**: "No tasks match the filter."
**Error outputs**:
- Invalid filter type: "Error: Choose 'status' or 'priority'."
- Invalid status: "Error: Choose 'pending' or 'completed'."
- Invalid priority: "Error: Choose 'low', 'medium', or 'high'."

### 7. Exit

**Flow**: No input required.
**Output**: "Goodbye!"
**Behavior**: Application terminates with exit code 0.

## Error Handling Contract

| Scenario | Behavior |
|----------|----------|
| Ctrl+C (KeyboardInterrupt) | Display "Goodbye!" and exit gracefully (code 0) |
| Unexpected exception | Display "An unexpected error occurred: {message}" via Rich, return to menu |
| Invalid menu selection | Display error, re-show menu |
| All input validation errors | Display specific error message, re-prompt for the same operation |
