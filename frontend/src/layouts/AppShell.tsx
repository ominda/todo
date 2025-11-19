import React from 'react'
import { Outlet } from 'react-router-dom'
import { TopBar } from '@/components/TopBar'
import { ProjectSidebar } from '@/components/ProjectSidebar'
import '@/styles/layout.css'

export const AppShell: React.FC = () => {
  return (
    <div className="app-shell">
      <TopBar />
      <div className="app-shell-body">
        <ProjectSidebar />
        <main className="app-shell-content">
          <Outlet />
        </main>
      </div>
    </div>
  )
}
