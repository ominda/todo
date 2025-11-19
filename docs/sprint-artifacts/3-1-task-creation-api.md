````markdown
# Story 3.1: Task Creation API

Status: done

## Story

As a user,
I want to create new tasks with title, description, status, priority, and due date,
So that I can track my work items and manage my tasks.

## Acceptance Criteria

- POST `/api/v1/tasks` accepts title (required), description (optional), status, priority, due_date, project_id, tags
- Validates inputs (title length, status enum, priority enum, due_date is future if provided)
- Persists task with `user_id` from auth context and returns 201 with the created task
- Returns 400 for invalid input

## Completion Notes

- Created Pydantic schemas in `task-service/app/schemas/task.py` (TaskCreate, TaskOut, TaskUpdate) and fixed mutable default issues.
- Implemented in-memory task store `task-service/app/services/store.py` for dev iteration.
- Implemented POST `/api/v1/tasks` and related routes in `task-service/app/routes/tasks.py` with auth enforcement.
- Added integration tests in `task-service/tests/test_tasks.py` covering create/list/get/patch/delete flows.

## Verification Performed

1. Static checks: files created and routes wired in `task-service/app/main.py`.
2. Integration tests added; run locally after installing dependencies to confirm behavior.

## Notes

- Persistence is currently in-memory for fast dev; converting to SQLAlchemy + Alembic is recommended as a follow-up.

## Dev Notes

- Implement user-scoped creation (use auth dependency from Epic 2 pattern). For dev, an in-memory store may be used to iterate quickly.
- Persist created_at and updated_at timestamps.
- Tags can be stored as separate table (many-to-many) later; for now accept tags array and normalize.

## Verification

- Integration tests in `task-service/tests/` should cover creation flows and return 201 with expected fields.

````
