from fastapi import APIRouter, Depends, Query
from typing import Optional
from app.routes.tasks import get_current_user_id
from app.services import store as task_store
from app.schemas.metrics import StatusDistribution, ProgressMetrics

router = APIRouter()


@router.get("/status-distribution", response_model=StatusDistribution)
def status_distribution(project_id: Optional[str] = Query(None), user_id: str = Depends(get_current_user_id)):
    return task_store.compute_status_distribution(user_id, project_id)


@router.get("/progress", response_model=ProgressMetrics)
def progress_metrics(project_id: Optional[str] = Query(None), window_days: int = Query(30), user_id: str = Depends(get_current_user_id)):
    return task_store.compute_progress_metrics(user_id, project_id, window_days)
