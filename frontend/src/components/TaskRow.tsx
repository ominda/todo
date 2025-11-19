import React from 'react'
import { Task } from '@/types'

interface TaskRowProps {
  task: Task
  onTaskClick: (task: Task) => void
}

export const TaskRow: React.FC<TaskRowProps> = ({ task, onTaskClick }) => {
  const isOverdue = task.due_date && new Date(task.due_date) < new Date()

  return (
    <tr className={`task-row ${isOverdue ? 'overdue' : ''}`} onClick={() => onTaskClick(task)}>
      <td>{task.title}</td>
      <td className={`status status-${task.status.toLowerCase()}`}>{task.status}</td>
      <td className={`priority priority-${task.priority.toLowerCase()}`}>{task.priority}</td>
      <td>{task.due_date ? new Date(task.due_date).toLocaleDateString() : '-'}</td>
      <td>{task.tags.join(', ') || '-'}</td>
    </tr>
  )
}
