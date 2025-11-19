import React from 'react'
import { useAuth } from '@/hooks/useAuth'

export const TopBar: React.FC = () => {
  const { user, logout } = useAuth()

  return (
    <div className="top-bar">
      <div className="top-bar-title">ToDo</div>
      <div className="top-bar-user">
        {user && (
          <>
            <span>{user.name}</span>
            <button onClick={logout} className="logout-btn">
              Logout
            </button>
          </>
        )}
      </div>
    </div>
  )
}
