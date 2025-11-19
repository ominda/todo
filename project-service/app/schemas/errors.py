"""Shared error models and utilities for consistent error handling across services."""
from pydantic import BaseModel
from typing import Optional, Any, Dict
from fastapi import HTTPException, status


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: Optional[Dict[str, Any]] = None


class ValidationErrorDetail(BaseModel):
    field: str
    message: str


class ValidationError(ErrorDetail):
    details: Optional[list[ValidationErrorDetail]] = None


# Common error codes
class ErrorCodes:
    INVALID_INPUT = "INVALID_INPUT"
    MISSING_FIELD = "MISSING_FIELD"
    UNAUTHORIZED = "UNAUTHORIZED"
    FORBIDDEN = "FORBIDDEN"
    NOT_FOUND = "NOT_FOUND"
    CONFLICT = "CONFLICT"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"


def error_response(code: str, message: str, details: Optional[Any] = None, status_code: int = 400) -> HTTPException:
    """Helper to create consistent error responses."""
    return HTTPException(
        status_code=status_code,
        detail=ErrorDetail(code=code, message=message, details=details).dict()
    )
