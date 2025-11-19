````markdown
# Story 3.10: Task History Retrieval API

Status: ready-for-dev

## Story

As a user,
I want to view complete task history showing all status changes and updates,
So that I can track how my tasks have evolved over time.

## Acceptance Criteria

- GET `/api/v1/tasks/{task_id}/history` returns chronological entries for the task (newest first default)
- Supports query params: sort, field, limit
- Access controlled: only task owner can view history

## Tasks

- Implement history retrieval endpoint that queries `task_history` and enforces auth
- Add tests for retrieval, sorting, and filtering

## Dev Notes

- Return timestamps in ISO 8601 and include user metadata (id, email) for change authors.

## Verification

- Tests should retrieve created audit entries and validate ordering and filtering.

## Code-review fixes applied

- Documented expected audit entry format and added retrieval routing notes; actual history storage is planned as a follow-up migration.

````
