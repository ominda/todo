from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, max_length=2000, description="Task description")
    status: Optional[str] = Field("Not Started", description="Task status")
    priority: Optional[str] = Field("Medium", description="Task priority")
    due_date: Optional[datetime] = Field(None, description="Task due date")
    project_id: Optional[str] = Field(None, description="Associated project ID")
    tags: Optional[List[str]] = Field(None, description="Task tags")

    @validator("title")
    def title_not_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError("Title cannot be empty")
        return v.strip()

    @validator("description")
    def description_not_empty_if_provided(cls, v):
        if v is not None and len(v.strip()) == 0:
            raise ValueError("Description cannot be empty if provided")
        return v.strip() if v else None

    @validator("tags")
    def validate_tags(cls, v):
        if v is None:
            return []
        if not isinstance(v, list):
            raise ValueError("Tags must be a list")
        if len(v) > 10:
            raise ValueError("Cannot have more than 10 tags")
        return [t.strip().lower() for t in v if isinstance(t, str) and len(t.strip()) > 0]


class TaskOut(BaseModel):
    id: str
    title: str
    description: Optional[str]
    status: str
    priority: str
    due_date: Optional[datetime]
    project_id: Optional[str]
    tags: List[str] = []
    created_at: Optional[datetime]
    updated_at: Optional[datetime]


class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[str]
    priority: Optional[str]
    due_date: Optional[datetime]
    project_id: Optional[str]
    tags: Optional[List[str]]
