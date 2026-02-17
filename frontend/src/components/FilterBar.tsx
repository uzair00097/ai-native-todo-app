"use client";

interface FilterBarProps {
  filterStatus: string | undefined;
  onStatusChange: (status: string | undefined) => void;
  filterPriority: string | undefined;
  onPriorityChange: (priority: string | undefined) => void;
}

export function FilterBar({
  filterStatus,
  onStatusChange,
  filterPriority,
  onPriorityChange,
}: FilterBarProps) {
  return (
    <div className="flex flex-wrap gap-4 rounded-lg border border-gray-200 p-4">
      <div>
        <label
          htmlFor="filter-status"
          className="mb-1 block text-xs font-medium text-gray-500"
        >
          Status
        </label>
        <select
          id="filter-status"
          value={filterStatus ?? ""}
          onChange={(e) => onStatusChange(e.target.value || undefined)}
          className="rounded border border-gray-300 px-3 py-1.5 text-sm"
        >
          <option value="">All</option>
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>
      </div>

      <div>
        <label
          htmlFor="filter-priority"
          className="mb-1 block text-xs font-medium text-gray-500"
        >
          Priority
        </label>
        <select
          id="filter-priority"
          value={filterPriority ?? ""}
          onChange={(e) => onPriorityChange(e.target.value || undefined)}
          className="rounded border border-gray-300 px-3 py-1.5 text-sm"
        >
          <option value="">All</option>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>
    </div>
  );
}
