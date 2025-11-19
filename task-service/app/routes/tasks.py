from fastapi import APIRouter, HTTPException, Header, Depends, status, Query
from typing import Optional
from app.schemas.task import TaskCreate, TaskOut, TaskUpdate
from app.schemas.metrics import HistoryItem
from app.services import store as task_store
from app.services import auth as auth_utils
from jose import JWTError
from fastapi import HTTPException

router = APIRouter()


def get_current_user_id(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    try:
        scheme, token = authorization.split()
        if scheme.lower() != "bearer":
            raise HTTPException(status_code=401, detail="Invalid auth scheme")
    except ValueError:
        raise HTTPException(status_code=401, detail="Malformed authorization header")
    try:
        payload = auth_utils.decode_token(token)
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return payload.get("sub")


@router.post("/", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, user_id: str = Depends(get_current_user_id)):
    created = task_store.create_task(user_id, task.dict())
    return created


@router.get("/", response_model=list[TaskOut])
def list_tasks(status: Optional[str] = Query(None), priority: Optional[str] = Query(None), project_id: Optional[str] = Query(None), limit: int = Query(50), offset: int = Query(0), user_id: str = Depends(get_current_user_id)):
    filters = {"status": status, "priority": priority, "project_id": project_id, "limit": limit, "offset": offset}
    results = task_store.list_tasks(user_id, filters)
    return results


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: str, user_id: str = Depends(get_current_user_id)):
    t = task_store.get_task_by_id(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    if t.get("user_id") != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    return t


@router.patch("/{task_id}", response_model=TaskOut)
def patch_task(task_id: str, payload: TaskUpdate, user_id: str = Depends(get_current_user_id)):
    t = task_store.get_task_by_id(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    if t.get("user_id") != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    updated = task_store.update_task(task_id, payload.dict(exclude_unset=True), actor_id=user_id)
    return updated


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, user_id: str = Depends(get_current_user_id)):
    t = task_store.get_task_by_id(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    if t.get("user_id") != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    task_store.soft_delete(task_id, actor_id=user_id)
    return None



@router.get("/{task_id}/history", response_model=list[HistoryItem])
def task_history(task_id: str, user_id: str = Depends(get_current_user_id)):
    t = task_store.get_task_by_id(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    # only owner allowed for now
    if t.get("user_id") != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")
    return task_store.get_history(task_id)
