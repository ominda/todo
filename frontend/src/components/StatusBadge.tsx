import React from 'react'

interface StatusBadgeProps {
  status: string
}

export const StatusBadge: React.FC<StatusBadgeProps> = ({ status }) => {
  const getStatusColor = (s: string) => {
    switch (s.toLowerCase()) {
      case 'done':
      case 'completed':
        return 'status-done'
      case 'in progress':
      case 'in-progress':
        return 'status-in-progress'
      case 'not started':
      case 'not-started':
        return 'status-not-started'
      case 'on hold':
      case 'on-hold':
        return 'status-on-hold'
      default:
        return 'status-unknown'
    }
  }

  return <span className={`status-badge ${getStatusColor(status)}`}>{status}</span>
}
