````markdown
# Story 3.3: Task Detail Retrieval API

Status: done

## Story

As a user,
I want to view detailed information for a specific task,
So that I can see all task details and history.

## Acceptance Criteria

- GET `/api/v1/tasks/{task_id}` returns full task object if it belongs to authenticated user
- Returns 404 if not found, 403 if belongs to another user

## Tasks

- Implement detail endpoint with authorization check
- Add tests for found, not found, and forbidden cases

## Dev Notes

- Include related data: tags and project info (project minimal stub until Project Service implemented)

## Completion Notes

- Implemented GET `/api/v1/tasks/{task_id}` in `task-service/app/routes/tasks.py` with ownership checks.
- JWT decoding and error handling added; invalid/expired tokens return 401.

## Verification Performed

1. Integration test fetches created task and verifies ownership enforcement.
2. Invalid token scenarios are handled and mapped to 401 responses.

````
