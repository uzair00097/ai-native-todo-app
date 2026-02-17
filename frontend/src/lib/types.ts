export type Priority = "low" | "medium" | "high";
export type Status = "pending" | "completed";

export interface Task {
  id: number;
  title: string;
  description: string;
  priority: Priority;
  status: Status;
  created_at: string;
}

export interface TaskCreate {
  title: string;
  description?: string;
  priority?: Priority;
}

export interface TaskUpdate {
  title?: string;
  description?: string;
  priority?: Priority;
}
