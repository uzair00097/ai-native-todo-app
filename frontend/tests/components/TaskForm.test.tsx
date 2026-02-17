import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi } from "vitest";
import { TaskForm } from "@/components/TaskForm";

describe("TaskForm", () => {
  it("renders form fields", () => {
    render(<TaskForm onSubmit={vi.fn()} />);
    expect(screen.getByLabelText(/title/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/description/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/priority/i)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /add task/i })).toBeInTheDocument();
  });

  it("submits valid form data", async () => {
    const onSubmit = vi.fn().mockResolvedValue({});
    render(<TaskForm onSubmit={onSubmit} />);

    await userEvent.type(screen.getByLabelText(/title/i), "New task");
    await userEvent.click(screen.getByRole("button", { name: /add task/i }));

    expect(onSubmit).toHaveBeenCalledWith({
      title: "New task",
      description: "",
      priority: "medium",
    });
  });

  it("clears form after successful submit", async () => {
    const onSubmit = vi.fn().mockResolvedValue({});
    render(<TaskForm onSubmit={onSubmit} />);

    const titleInput = screen.getByLabelText(/title/i) as HTMLInputElement;
    await userEvent.type(titleInput, "New task");
    await userEvent.click(screen.getByRole("button", { name: /add task/i }));

    expect(titleInput.value).toBe("");
  });

  it("shows error on submit failure", async () => {
    const onSubmit = vi.fn().mockRejectedValue(new Error("Server error"));
    render(<TaskForm onSubmit={onSubmit} />);

    await userEvent.type(screen.getByLabelText(/title/i), "New task");
    await userEvent.click(screen.getByRole("button", { name: /add task/i }));

    expect(screen.getByRole("alert")).toHaveTextContent("Server error");
  });

  it("validates empty title", async () => {
    const onSubmit = vi.fn();
    render(<TaskForm onSubmit={onSubmit} />);

    // The form uses HTML required attribute, but Zod also validates.
    // We'll test Zod validation by clearing a pre-filled field.
    const titleInput = screen.getByLabelText(/title/i);
    await userEvent.type(titleInput, "   ");
    // Manually submit by clicking the button
    await userEvent.click(screen.getByRole("button", { name: /add task/i }));

    // onSubmit should not have been called
    expect(onSubmit).not.toHaveBeenCalled();
  });
});
