import React, { useState } from 'react'

export const ProjectSidebar: React.FC = () => {
  const [projects] = useState<any[]>([])
  const [selectedProject, setSelectedProject] = useState<string | null>(null)

  return (
    <aside className="sidebar">
      <div className="sidebar-header">Projects</div>
      <div className="sidebar-content">
        {projects.length === 0 ? (
          <p>No projects yet</p>
        ) : (
          projects.map((p) => (
            <div
              key={p.id}
              className={`project-item ${selectedProject === p.id ? 'active' : ''}`}
              onClick={() => setSelectedProject(p.id)}
            >
              {p.name}
            </div>
          ))
        )}
      </div>
      <button className="btn-create-project">+ Create Project</button>
    </aside>
  )
}
