"use client";

import { useState } from "react";
import { TaskTable } from "@/components/TaskTable";
import { TaskForm } from "@/components/TaskForm";
import { FilterBar } from "@/components/FilterBar";
import { ConfirmDialog } from "@/components/ConfirmDialog";
import { useTasks } from "@/hooks/useTasks";

export default function Home() {
  const {
    tasks,
    loading,
    error,
    addTask,
    editTask,
    removeTask,
    toggleTaskStatus,
    filterStatus,
    setFilterStatus,
    filterPriority,
    setFilterPriority,
  } = useTasks();

  const [deleteTarget, setDeleteTarget] = useState<number | null>(null);

  async function handleDelete() {
    if (deleteTarget !== null) {
      await removeTask(deleteTarget);
      setDeleteTarget(null);
    }
  }

  return (
    <div className="mx-auto max-w-4xl px-4 py-8">
      <h1 className="mb-8 text-3xl font-bold text-gray-900">To-Do Application</h1>

      <div className="mb-6">
        <TaskForm onSubmit={addTask} />
      </div>

      <div className="mb-4">
        <FilterBar
          filterStatus={filterStatus}
          onStatusChange={setFilterStatus}
          filterPriority={filterPriority}
          onPriorityChange={setFilterPriority}
        />
      </div>

      {error && (
        <div className="mb-4 rounded bg-red-50 p-3 text-sm text-red-600" role="alert">
          {error}
        </div>
      )}

      {loading ? (
        <div className="py-8 text-center text-gray-500">Loading tasks...</div>
      ) : (
        <TaskTable
          tasks={tasks}
          onToggle={toggleTaskStatus}
          onEdit={editTask}
          onDelete={(id) => setDeleteTarget(id)}
        />
      )}

      <ConfirmDialog
        open={deleteTarget !== null}
        message="Are you sure you want to delete this task? This action cannot be undone."
        onConfirm={handleDelete}
        onCancel={() => setDeleteTarget(null)}
      />
    </div>
  );
}
