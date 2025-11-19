from pydantic import BaseModel, EmailStr, constr, Field, validator
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: constr(min_length=8) = Field(..., description="Password must be at least 8 characters")
    name: Optional[str] = Field(None, max_length=200, description="User full name")

    @validator("name")
    def name_not_empty_if_provided(cls, v):
        if v is not None and len(v.strip()) == 0:
            raise ValueError("Name cannot be empty if provided")
        return v.strip() if v else None


class UserOut(BaseModel):
    id: str
    email: EmailStr
    name: Optional[str] = None
    created_at: Optional[datetime] = None


class Token(BaseModel):
    access_token: str
    token_type: str = "Bearer"
    expires_in: int
