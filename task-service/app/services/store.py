"""In-memory task store for dev and tests.

Added: history tracking, status distribution and progress metrics helpers.
"""
from typing import Dict, Any, List, Optional
import uuid
from datetime import datetime, timedelta

# tasks keyed by id
_TASKS: Dict[str, Dict[str, Any]] = {}


def _append_history(task: Dict[str, Any], actor_id: Optional[str], event_type: str, payload: Dict[str, Any]):
    now = datetime.utcnow()
    entry = {
        "timestamp": now,
        "actor_id": actor_id,
        "event_type": event_type,
        "payload": payload,
    }
    task.setdefault("history", []).append(entry)


def create_task(user_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    task_id = str(uuid.uuid4())
    now = datetime.utcnow()
    # normalize tags to list
    tags = payload.get("tags") or []
    if tags is None:
        tags = []
    task = {
        "id": task_id,
        "user_id": user_id,
        "title": payload.get("title"),
        "description": payload.get("description"),
        "status": payload.get("status", "Not Started"),
        "priority": payload.get("priority", "Medium"),
        "due_date": payload.get("due_date"),
        "project_id": payload.get("project_id"),
        "tags": [t.strip().lower() for t in tags if isinstance(t, str)],
        "created_at": now,
        "updated_at": now,
        "completed_at": None,
        "deleted_at": None,
        "history": [],
    }
    _TASKS[task_id] = task
    _append_history(task, user_id, "created", {"title": task["title"]})
    return task


def list_tasks(user_id: str, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
    results = []
    for t in _TASKS.values():
        if t.get("deleted_at"):
            continue
        if t.get("user_id") != user_id:
            continue
        match = True
        status = filters.get("status")
        if status and t.get("status") != status:
            match = False
        priority = filters.get("priority")
        if priority and t.get("priority") != priority:
            match = False
        project_id = filters.get("project_id")
        if project_id and t.get("project_id") != project_id:
            match = False
        if match:
            results.append(t)
    # simple pagination
    limit = int(filters.get("limit", 50))
    offset = int(filters.get("offset", 0))
    return results[offset: offset + limit]


def get_task_by_id(task_id: str) -> Optional[Dict[str, Any]]:
    t = _TASKS.get(task_id)
    if not t or t.get("deleted_at"):
        return None
    return t


def update_task(task_id: str, changes: Dict[str, Any], actor_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
    t = _TASKS.get(task_id)
    if not t or t.get("deleted_at"):
        return None
    # detect status change
    old_status = t.get("status")
    for k, v in changes.items():
        if k in ("title", "description", "status", "priority", "due_date", "project_id", "tags"):
            t[k] = v
    t["updated_at"] = datetime.utcnow()
    # if status became a completed state, set completed_at
    new_status = t.get("status")
    if old_status != new_status and new_status and new_status.lower() in ("done", "completed"):
        t["completed_at"] = datetime.utcnow()
        _append_history(t, actor_id, "status_changed", {"from": old_status, "to": new_status})
    else:
        # record generic update
        _append_history(t, actor_id, "updated", {"changes": changes})
    return t


def soft_delete(task_id: str, actor_id: Optional[str] = None) -> bool:
    t = _TASKS.get(task_id)
    if not t or t.get("deleted_at"):
        return False
    t["deleted_at"] = datetime.utcnow()
    _append_history(t, actor_id, "deleted", {})
    return True


def get_history(task_id: str) -> List[Dict[str, Any]]:
    t = _TASKS.get(task_id)
    if not t:
        return []
    return sorted(t.get("history", []), key=lambda e: e["timestamp"])


def compute_status_distribution(user_id: str, project_id: Optional[str] = None) -> Dict[str, Any]:
    counts: Dict[str, int] = {}
    total = 0
    for t in _TASKS.values():
        if t.get("deleted_at"):
            continue
        if t.get("user_id") != user_id:
            continue
        if project_id and t.get("project_id") != project_id:
            continue
        status = (t.get("status") or "unknown").lower()
        counts[status] = counts.get(status, 0) + 1
        total += 1
    percentages = {s: (c / total * 100) if total > 0 else 0.0 for s, c in counts.items()}
    return {"total": total, "counts": counts, "percentages": percentages}


def compute_progress_metrics(user_id: str, project_id: Optional[str] = None, window_days: int = 30) -> Dict[str, Any]:
    now = datetime.utcnow()
    window_start = now - timedelta(days=window_days)
    total = 0
    completed = 0
    lead_times = []
    for t in _TASKS.values():
        if t.get("deleted_at"):
            continue
        if t.get("user_id") != user_id:
            continue
        if project_id and t.get("project_id") != project_id:
            continue
        created_at = t.get("created_at")
        completed_at = t.get("completed_at")
        # consider tasks created or completed in the window
        if created_at and created_at >= window_start:
            total += 1
        if completed_at and completed_at >= window_start:
            completed += 1
            if created_at:
                lead_times.append((completed_at - created_at).total_seconds() / 86400.0)
    completed_ratio = (completed / total) if total > 0 else 0.0
    average_lead_time_days = (sum(lead_times) / len(lead_times)) if lead_times else 0.0
    return {
        "total_tasks_in_window": total,
        "completed_tasks_in_window": completed,
        "completed_ratio": completed_ratio,
        "average_lead_time_days": round(average_lead_time_days, 2),
        "window_start": window_start,
        "window_end": now,
    }
