# Frontend Skill — Next.js Application Runbook

## Overview

This skill covers the Next.js frontend: pages, components, hooks, API client, validation, and TypeScript patterns. All patterns reference the existing codebase in `frontend/src/`.

## Tech Stack

| Tool | Purpose |
|---|---|
| Next.js 16 | React framework (App Router) |
| React 19 | UI library |
| TypeScript 5 | Type safety |
| Tailwind CSS 4 | Styling |
| Zod 4 | Form validation |
| Vitest | Testing |

## Project Structure

```
frontend/src/
├── app/
│   ├── layout.tsx    # Root layout (server component, fonts, metadata)
│   ├── page.tsx      # Home page ("use client", composes components)
│   └── globals.css   # Tailwind imports
├── components/
│   ├── TaskForm.tsx   # Create task form with Zod validation
│   ├── TaskTable.tsx  # Task list with actions
│   ├── FilterBar.tsx  # Status/priority filters
│   └── ConfirmDialog.tsx  # Delete confirmation
├── hooks/
│   └── useTasks.ts   # Task state management hook
└── lib/
    ├── api.ts         # API client functions
    ├── types.ts       # TypeScript interfaces
    └── validation.ts  # Zod schemas
```

## API Client Pattern

From `frontend/src/lib/api.ts`:

```typescript
const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    const body = await res.json().catch(() => null);
    throw new Error(body?.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

export async function fetchTasks(status?: string, priority?: string): Promise<Task[]> {
  const url = new URL(`${API_URL}/tasks/`);
  if (status) url.searchParams.set("status", status);
  if (priority) url.searchParams.set("priority", priority);
  const res = await fetch(url.toString());
  return handleResponse<Task[]>(res);
}
```

Key conventions:
- Centralized `handleResponse<T>()` for error extraction
- `NEXT_PUBLIC_API_URL` env var with localhost fallback
- Each function is a standalone async export
- Backend `detail` field used for error messages

## TypeScript Types

From `frontend/src/lib/types.ts`:

```typescript
export type Priority = "low" | "medium" | "high";
export type Status = "pending" | "completed";

export interface Task {
  id: number;
  title: string;
  description: string | null;
  priority: Priority;
  status: Status;
  created_at: string;
}

export interface TaskCreate {
  title: string;
  description?: string;
  priority?: Priority;
}
```

Rules:
- Use `interface` for object shapes, `type` for unions/literals
- Mirror backend schemas exactly
- `created_at` is `string` (ISO format from API)

## Zod Validation

From `frontend/src/lib/validation.ts`:

```typescript
import { z } from "zod";

export const taskCreateSchema = z.object({
  title: z.string().trim().min(1, "Title is required").max(200),
  description: z.string().trim().max(1000).optional().or(z.literal("")),
  priority: z.enum(["low", "medium", "high"]).default("medium"),
});

export type TaskCreateInput = z.infer<typeof taskCreateSchema>;
```

Pattern:
- Zod schemas in `lib/validation.ts`
- Inferred types via `z.infer<>`
- Validate in form components before API call

## Hook Pattern

From `frontend/src/hooks/useTasks.ts`:

```typescript
"use client";

export function useTasks() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const refreshTasks = useCallback(async () => {
    setLoading(true);
    try {
      const data = await fetchTasks(filterStatus, filterPriority);
      setTasks(data);
      setError(null);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to load tasks");
    } finally {
      setLoading(false);
    }
  }, [filterStatus, filterPriority]);

  // Mutations: addTask, editTask, removeTask, toggleTaskStatus
  // Each calls API then refreshTasks()

  return { tasks, loading, error, addTask, editTask, removeTask, toggleTaskStatus, ... };
}
```

Rules:
- One hook per domain (e.g., `useTasks`, `useAuth`)
- Hooks in `frontend/src/hooks/`
- `"use client"` directive required
- State: data array, loading boolean, error string
- Mutations call API then refresh
- Return object with state + actions

## Component Pattern

From `frontend/src/components/TaskForm.tsx`:

```typescript
"use client";

interface TaskFormProps {
  onSubmit: (data: TaskCreate) => Promise<void>;
}

export function TaskForm({ onSubmit }: TaskFormProps) {
  // Local form state
  // Zod validation on submit
  // Error display
  // Reset on success
}
```

Rules:
- Functional components with typed props interface
- `"use client"` for interactive components
- Props for callbacks (parent controls data flow)
- Form components handle their own validation
- Display components are presentational (no API calls)

## Page Pattern (App Router)

From `frontend/src/app/page.tsx`:

```typescript
"use client";

export default function Home() {
  const { tasks, loading, error, addTask, ... } = useTasks();

  return (
    <main>
      <TaskForm onSubmit={addTask} />
      <FilterBar ... />
      <TaskTable tasks={tasks} ... />
    </main>
  );
}
```

Rules:
- Pages compose hooks + components
- `"use client"` for pages with interactivity
- Server components for static layouts only (e.g., `layout.tsx`)
- Path alias: `@/` maps to `./src/`

## Adding a New Feature

1. **Types**: Add interfaces in `lib/types.ts`
2. **Validation**: Add Zod schemas in `lib/validation.ts`
3. **API Client**: Add functions in `lib/api.ts`
4. **Hook**: Create `hooks/useFeature.ts`
5. **Components**: Create in `components/`
6. **Page**: Create or update in `app/`

## Quality Checks

Before committing frontend changes:
1. `cd frontend && npm run build` — no build errors
2. `cd frontend && npx vitest run` — all tests pass
3. `cd frontend && npm run lint` — no lint errors
4. `cd frontend && npx tsc --noEmit` — no type errors
5. Manual test: `cd frontend && npm run dev` then verify in browser
