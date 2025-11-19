"""Dependency placeholders for project-service."""
from typing import AsyncGenerator
from .database import get_db

async def get_db_dep() -> AsyncGenerator:
    async for db in get_db():
        yield db
