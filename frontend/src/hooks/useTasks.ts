"use client";

import { useCallback, useEffect, useState } from "react";
import * as api from "@/lib/api";
import type { Task, TaskCreate, TaskUpdate } from "@/lib/types";

export function useTasks() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [filterStatus, setFilterStatus] = useState<string | undefined>();
  const [filterPriority, setFilterPriority] = useState<string | undefined>();

  const refreshTasks = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.fetchTasks({
        status: filterStatus,
        priority: filterPriority,
      });
      setTasks(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to fetch tasks");
    } finally {
      setLoading(false);
    }
  }, [filterStatus, filterPriority]);

  useEffect(() => {
    refreshTasks();
  }, [refreshTasks]);

  const addTask = useCallback(
    async (data: TaskCreate) => {
      const task = await api.createTask(data);
      await refreshTasks();
      return task;
    },
    [refreshTasks],
  );

  const editTask = useCallback(
    async (id: number, data: TaskUpdate) => {
      const task = await api.updateTask(id, data);
      await refreshTasks();
      return task;
    },
    [refreshTasks],
  );

  const removeTask = useCallback(
    async (id: number) => {
      await api.deleteTask(id);
      await refreshTasks();
    },
    [refreshTasks],
  );

  const toggleTaskStatus = useCallback(
    async (id: number) => {
      const task = await api.toggleTask(id);
      await refreshTasks();
      return task;
    },
    [refreshTasks],
  );

  return {
    tasks,
    loading,
    error,
    addTask,
    editTask,
    removeTask,
    toggleTaskStatus,
    refreshTasks,
    filterStatus,
    setFilterStatus,
    filterPriority,
    setFilterPriority,
  };
}
