from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from ..schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from ..services.store import store
from ..services.auth import get_current_user_id

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("/", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectCreate, user_id: str = Depends(get_current_user_id)):
    return store.create_project(user_id, payload)


@router.get("/", response_model=List[ProjectOut])
def list_projects(user_id: str = Depends(get_current_user_id)):
    return store.list_projects(user_id)


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: str, user_id: str = Depends(get_current_user_id)):
    p = store.get_project(project_id, user_id)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return p


@router.patch("/{project_id}", response_model=ProjectOut)
def update_project(project_id: str, payload: ProjectUpdate, user_id: str = Depends(get_current_user_id)):
    p = store.update_project(project_id, user_id, payload)
    if not p:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return p


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: str, user_id: str = Depends(get_current_user_id)):
    ok = store.delete_project(project_id, user_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return None
