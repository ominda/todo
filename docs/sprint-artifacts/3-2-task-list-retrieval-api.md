````markdown
# Story 3.2: Task List Retrieval API

Status: done

## Story

As a user,
I want to view a list of all my tasks,
So that I can see all my work items in one place.

## Acceptance Criteria

- GET `/api/v1/tasks` returns tasks for authenticated user
- Support filters: status, priority, project_id; pagination: limit & offset; sort param
- Default limit 50, max 100; returns empty array if none

## Tasks

- Implement listing route with query params and validation
- Ensure DB queries are filtered by user_id
- Add tests for filtering, pagination, and unauthorized access

## Dev Notes

- Use indexes on user_id and project_id for performance. For dev in-memory store, implement filtering logic to mimic DB behavior.

## Completion Notes

- Implemented list endpoint in `task-service/app/routes/tasks.py` which supports filtering (status, priority, project_id), pagination (limit/offset), and is user-scoped via JWT auth.
- Added in-memory filter semantics in `task-service/app/services/store.py` to mimic DB behavior for dev tests.

## Verification Performed

1. Integration test creates a task and confirms it appears in list responses filtered by owner.
2. Filters and pagination behavior implemented in the dev store and documented for DB migration.

````
