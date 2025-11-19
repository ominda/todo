import React, { useState, useEffect } from 'react'
import { Task, StatusDistribution, ProgressMetrics } from '@/types'

export const Dashboard: React.FC = () => {
  const [tasks, setTasks] = useState<Task[]>([])
  const [distribution, setDistribution] = useState<StatusDistribution | null>(null)
  const [metrics, setMetrics] = useState<ProgressMetrics | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Mock fetch
    setLoading(false)
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div className="dashboard">
      <h1>Dashboard</h1>
      <div className="dashboard-grid">
        <div className="metrics-widget">
          <h2>Task Status Distribution</h2>
          {distribution && <div>{distribution.total} total tasks</div>}
        </div>
        <div className="progress-widget">
          <h2>Progress</h2>
          {metrics && <div>Completion Ratio: {(metrics.completed_ratio * 100).toFixed(0)}%</div>}
        </div>
      </div>
      <div className="task-list-widget">
        <h2>Recent Tasks</h2>
        {tasks.length === 0 ? <p>No tasks yet</p> : <ul>{/* Tasks will render here */}</ul>}
      </div>
    </div>
  )
}
