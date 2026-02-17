import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi } from "vitest";
import { FilterBar } from "@/components/FilterBar";

describe("FilterBar", () => {
  it("renders status and priority dropdowns", () => {
    render(
      <FilterBar
        filterStatus={undefined}
        onStatusChange={vi.fn()}
        filterPriority={undefined}
        onPriorityChange={vi.fn()}
      />,
    );
    expect(screen.getByLabelText(/status/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/priority/i)).toBeInTheDocument();
  });

  it("calls onStatusChange when status selected", async () => {
    const onStatusChange = vi.fn();
    render(
      <FilterBar
        filterStatus={undefined}
        onStatusChange={onStatusChange}
        filterPriority={undefined}
        onPriorityChange={vi.fn()}
      />,
    );
    await userEvent.selectOptions(screen.getByLabelText(/status/i), "pending");
    expect(onStatusChange).toHaveBeenCalledWith("pending");
  });

  it("calls onPriorityChange when priority selected", async () => {
    const onPriorityChange = vi.fn();
    render(
      <FilterBar
        filterStatus={undefined}
        onStatusChange={vi.fn()}
        filterPriority={undefined}
        onPriorityChange={onPriorityChange}
      />,
    );
    await userEvent.selectOptions(screen.getByLabelText(/priority/i), "high");
    expect(onPriorityChange).toHaveBeenCalledWith("high");
  });

  it("calls with undefined when 'All' selected", async () => {
    const onStatusChange = vi.fn();
    render(
      <FilterBar
        filterStatus="pending"
        onStatusChange={onStatusChange}
        filterPriority={undefined}
        onPriorityChange={vi.fn()}
      />,
    );
    await userEvent.selectOptions(screen.getByLabelText(/status/i), "");
    expect(onStatusChange).toHaveBeenCalledWith(undefined);
  });
});
