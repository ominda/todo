````markdown
# Story 3.5: Task Deletion API

Status: done

## Story

As a user,
I want to delete tasks,
So that I can remove tasks that are no longer needed.

## Acceptance Criteria

- DELETE `/api/v1/tasks/{task_id}` performs a soft delete (set deleted_at) for owned tasks
- Removes tag associations and creates audit trail entry
- Returns 204 No Content on success

## Tasks

- Implement soft-delete behavior in Task model and endpoints
- Ensure queries filter out soft-deleted tasks by default
- Add tests for deletion behavior and forbidden access

## Dev Notes

- Soft delete keeps data for audit/history and allows recovery if needed.

## Completion Notes

- Implemented DELETE `/api/v1/tasks/{task_id}` which performs a soft delete (`deleted_at`) in the in-memory store and returns 204.
- Ownership checks enforced; subsequent GET returns 404 for deleted tasks.

## Verification Performed

1. Integration test deletes a task and verifies subsequent retrieval returns 404.
2. Soft-delete timestamp is recorded in the dev store for auditability.

````
