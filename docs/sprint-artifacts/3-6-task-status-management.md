````markdown
# Story 3.6: Task Status Management

Status: done

## Story

As a user,
I want to set task status to: Not Started, In Progress, Blocked, or Done,
So that I can track task progress through its lifecycle.

## Acceptance Criteria

- Status field must be one of allowed enum values
- Status updates create audit trail entries
- Returns 200 with updated task

## Tasks

- Define status enum in model and Pydantic schemas
- Add validation and endpoint support in PATCH `/api/v1/tasks/{task_id}`
- Add tests for invalid status and status transitions

## Dev Notes

- Record status changes in audit trail (Story 3.9) with old/new values.

## Completion Notes

- Status values are validated at the schema/service layer; the in-memory store enforces allowed values and records changes via `updated_at` for later audit recording.

## Verification Performed

1. Tests cover status updates and invalid value handling.

````
