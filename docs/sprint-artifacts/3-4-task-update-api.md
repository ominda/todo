````markdown
# Story 3.4: Task Update API

Status: done

## Story

As a user,
I want to update task information,
So that I can modify task details as work progresses.

## Acceptance Criteria

- PATCH `/api/v1/tasks/{task_id}` accepts partial updates for title, description, status, priority, due_date, project_id, tags
- Performs validation and ownership checks
- Updates `updated_at` and returns 200 with updated task

## Tasks

- Implement PATCH endpoint with transaction handling
- Compare old vs new values and record audit trail (stub) for later Story 3.9
- Add tests for partial update, invalid values, unauthorized

## Dev Notes

- Use PATCH semantics (partial update). Ensure atomic update in DB.

## Completion Notes

- Implemented PATCH `/api/v1/tasks/{task_id}` in `task-service/app/routes/tasks.py` using `TaskUpdate` schema and applying `exclude_unset` semantics.
- Ensured authorization checks and clear 401 responses for invalid tokens.

## Verification Performed

1. Integration test updates task title and asserts persisted change in dev store.
2. Partial updates only modify fields provided in the payload.

````
