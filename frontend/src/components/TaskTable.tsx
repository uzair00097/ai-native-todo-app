"use client";

import type { Task, TaskUpdate } from "@/lib/types";

const priorityColors: Record<string, string> = {
  low: "bg-green-100 text-green-800",
  medium: "bg-yellow-100 text-yellow-800",
  high: "bg-red-100 text-red-800",
};

const statusColors: Record<string, string> = {
  pending: "bg-gray-100 text-gray-800",
  completed: "bg-blue-100 text-blue-800",
};

interface TaskTableProps {
  tasks: Task[];
  onToggle?: (id: number) => void;
  onEdit?: (id: number, data: TaskUpdate) => void;
  onDelete?: (id: number) => void;
}

export function TaskTable({ tasks, onToggle, onEdit, onDelete }: TaskTableProps) {
  if (tasks.length === 0) {
    return (
      <div className="rounded-lg border border-gray-200 p-8 text-center text-gray-500">
        No tasks found. Create one to get started!
      </div>
    );
  }

  return (
    <div className="overflow-x-auto rounded-lg border border-gray-200">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Done
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Title
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Priority
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Status
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Created
            </th>
            <th className="px-4 py-3 text-left text-xs font-medium uppercase tracking-wider text-gray-500">
              Actions
            </th>
          </tr>
        </thead>
        <tbody className="divide-y divide-gray-200 bg-white">
          {tasks.map((task) => (
            <TaskRow
              key={task.id}
              task={task}
              onToggle={onToggle}
              onEdit={onEdit}
              onDelete={onDelete}
            />
          ))}
        </tbody>
      </table>
    </div>
  );
}

interface TaskRowProps {
  task: Task;
  onToggle?: (id: number) => void;
  onEdit?: (id: number, data: TaskUpdate) => void;
  onDelete?: (id: number) => void;
}

function TaskRow({ task, onToggle, onDelete }: TaskRowProps) {
  const isCompleted = task.status === "completed";

  return (
    <tr className={isCompleted ? "opacity-60" : ""}>
      <td className="px-4 py-3">
        <input
          type="checkbox"
          checked={isCompleted}
          onChange={() => onToggle?.(task.id)}
          className="h-4 w-4 rounded border-gray-300"
          aria-label={`Toggle ${task.title}`}
        />
      </td>
      <td className="px-4 py-3">
        <div className={isCompleted ? "line-through" : ""}>
          <span className="font-medium">{task.title}</span>
          {task.description && (
            <p className="text-sm text-gray-500">{task.description}</p>
          )}
        </div>
      </td>
      <td className="px-4 py-3">
        <span
          className={`inline-flex rounded-full px-2 py-1 text-xs font-semibold ${priorityColors[task.priority] ?? ""}`}
        >
          {task.priority}
        </span>
      </td>
      <td className="px-4 py-3">
        <span
          className={`inline-flex rounded-full px-2 py-1 text-xs font-semibold ${statusColors[task.status] ?? ""}`}
        >
          {task.status}
        </span>
      </td>
      <td className="px-4 py-3 text-sm text-gray-500">
        {new Date(task.created_at).toLocaleDateString()}
      </td>
      <td className="px-4 py-3">
        <button
          onClick={() => onDelete?.(task.id)}
          className="text-sm text-red-600 hover:text-red-800"
          aria-label={`Delete ${task.title}`}
        >
          Delete
        </button>
      </td>
    </tr>
  );
}
