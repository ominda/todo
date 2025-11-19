from typing import Dict, List, Optional
from datetime import datetime
import uuid
from ..schemas.project import ProjectOut, ProjectCreate, ProjectUpdate


class InMemoryProjectStore:
    def __init__(self):
        self._projects: Dict[str, Dict] = {}

    def create_project(self, owner_id: str, data: ProjectCreate) -> ProjectOut:
        now = datetime.utcnow()
        pid = str(uuid.uuid4())
        obj = {
            "id": pid,
            "name": data.name,
            "description": data.description,
            "owner_id": owner_id,
            "created_at": now,
            "updated_at": None,
        }
        self._projects[pid] = obj
        return ProjectOut(**obj)

    def list_projects(self, owner_id: str) -> List[ProjectOut]:
        return [ProjectOut(**p) for p in self._projects.values() if p["owner_id"] == owner_id]

    def get_project(self, project_id: str, owner_id: str) -> Optional[ProjectOut]:
        p = self._projects.get(project_id)
        if not p or p["owner_id"] != owner_id:
            return None
        return ProjectOut(**p)

    def update_project(self, project_id: str, owner_id: str, data: ProjectUpdate) -> Optional[ProjectOut]:
        p = self._projects.get(project_id)
        if not p or p["owner_id"] != owner_id:
            return None
        if data.name is not None:
            p["name"] = data.name
        if data.description is not None:
            p["description"] = data.description
        p["updated_at"] = datetime.utcnow()
        self._projects[project_id] = p
        return ProjectOut(**p)

    def delete_project(self, project_id: str, owner_id: str) -> bool:
        p = self._projects.get(project_id)
        if not p or p["owner_id"] != owner_id:
            return False
        del self._projects[project_id]
        return True


store = InMemoryProjectStore()
