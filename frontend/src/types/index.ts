export interface User {
  id: string
  email: string
  name: string
}

export interface Task {
  id: string
  user_id: string
  title: string
  description?: string
  status: string
  priority: string
  due_date?: string
  project_id?: string
  tags: string[]
  created_at: string
  updated_at: string
  completed_at?: string
}

export interface Project {
  id: string
  name: string
  description?: string
  owner_id: string
  created_at: string
  updated_at?: string
}

export interface HistoryItem {
  timestamp: string
  actor_id?: string
  event_type: string
  payload: Record<string, any>
}

export interface StatusDistribution {
  total: number
  counts: Record<string, number>
  percentages: Record<string, number>
}

export interface ProgressMetrics {
  total_tasks_in_window: number
  completed_tasks_in_window: number
  completed_ratio: number
  average_lead_time_days: number
  window_start: string
  window_end: string
}
