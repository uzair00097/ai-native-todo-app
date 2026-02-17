import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi } from "vitest";
import { TaskTable } from "@/components/TaskTable";
import type { Task } from "@/lib/types";

const mockTask: Task = {
  id: 1,
  title: "Buy groceries",
  description: "Milk and eggs",
  priority: "high",
  status: "pending",
  created_at: "2026-02-17T10:00:00Z",
};

const completedTask: Task = {
  ...mockTask,
  id: 2,
  title: "Done task",
  status: "completed",
};

describe("TaskTable", () => {
  it("shows empty state when no tasks", () => {
    render(<TaskTable tasks={[]} />);
    expect(screen.getByText(/no tasks found/i)).toBeInTheDocument();
  });

  it("renders tasks in a table", () => {
    render(<TaskTable tasks={[mockTask]} />);
    expect(screen.getByText("Buy groceries")).toBeInTheDocument();
    expect(screen.getByText("Milk and eggs")).toBeInTheDocument();
    expect(screen.getByText("high")).toBeInTheDocument();
    expect(screen.getByText("pending")).toBeInTheDocument();
  });

  it("renders multiple tasks", () => {
    render(<TaskTable tasks={[mockTask, completedTask]} />);
    expect(screen.getByText("Buy groceries")).toBeInTheDocument();
    expect(screen.getByText("Done task")).toBeInTheDocument();
  });

  it("calls onToggle when checkbox clicked", async () => {
    const onToggle = vi.fn();
    render(<TaskTable tasks={[mockTask]} onToggle={onToggle} />);
    const checkbox = screen.getByLabelText(/toggle buy groceries/i);
    await userEvent.click(checkbox);
    expect(onToggle).toHaveBeenCalledWith(1);
  });

  it("calls onDelete when delete button clicked", async () => {
    const onDelete = vi.fn();
    render(<TaskTable tasks={[mockTask]} onDelete={onDelete} />);
    const btn = screen.getByLabelText(/delete buy groceries/i);
    await userEvent.click(btn);
    expect(onDelete).toHaveBeenCalledWith(1);
  });

  it("shows completed task with line-through", () => {
    render(<TaskTable tasks={[completedTask]} />);
    const checkbox = screen.getByLabelText(/toggle done task/i) as HTMLInputElement;
    expect(checkbox.checked).toBe(true);
  });
});
