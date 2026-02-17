import type { Task, TaskCreate, TaskUpdate } from "./types";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const message = body?.detail ?? `Request failed with status ${response.status}`;
    throw new Error(message);
  }
  return response.json() as Promise<T>;
}

export async function fetchTasks(params?: {
  status?: string;
  priority?: string;
}): Promise<Task[]> {
  const url = new URL(`${API_URL}/tasks`);
  if (params?.status) url.searchParams.set("status", params.status);
  if (params?.priority) url.searchParams.set("priority", params.priority);
  const response = await fetch(url.toString());
  return handleResponse<Task[]>(response);
}

export async function createTask(data: TaskCreate): Promise<Task> {
  const response = await fetch(`${API_URL}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<Task>(response);
}

export async function updateTask(id: number, data: TaskUpdate): Promise<Task> {
  const response = await fetch(`${API_URL}/tasks/${id}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<Task>(response);
}

export async function deleteTask(id: number): Promise<void> {
  const response = await fetch(`${API_URL}/tasks/${id}`, {
    method: "DELETE",
  });
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    throw new Error(body?.detail ?? `Delete failed with status ${response.status}`);
  }
}

export async function toggleTask(id: number): Promise<Task> {
  const response = await fetch(`${API_URL}/tasks/${id}/toggle`, {
    method: "PATCH",
  });
  return handleResponse<Task>(response);
}
