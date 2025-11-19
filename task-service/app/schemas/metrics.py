from typing import Dict, Any, Optional, List
from pydantic import BaseModel
from datetime import datetime


class StatusDistribution(BaseModel):
    total: int
    counts: Dict[str, int]
    percentages: Dict[str, float]


class ProgressMetrics(BaseModel):
    total_tasks_in_window: int
    completed_tasks_in_window: int
    completed_ratio: float
    average_lead_time_days: float
    window_start: datetime
    window_end: datetime


class HistoryItem(BaseModel):
    timestamp: datetime
    actor_id: Optional[str]
    event_type: str
    payload: Dict[str, Any]
