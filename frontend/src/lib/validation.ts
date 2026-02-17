import { z } from "zod/v4";

export const taskCreateSchema = z.object({
  title: z
    .string()
    .trim()
    .min(1, "Title is required")
    .max(200, "Title must be 200 characters or fewer"),
  description: z.string().optional().default(""),
  priority: z.enum(["low", "medium", "high"]).optional().default("medium"),
});

export type TaskCreateInput = z.infer<typeof taskCreateSchema>;
