````markdown
# Story 4.6: Task-Project Association API

Status: ready-for-dev

## Story

As a user,
I want to associate tasks with projects,
So that I can organize tasks by project.

## Acceptance Criteria

- PATCH `/api/v1/tasks/{task_id}` accepts `project_id` to assign/unassign a task
- Validates both task and project exist and belong to the authenticated user
- Returns 200 with updated task

## Tasks

- Implement association handling in task update endpoint and validate project ownership
- Add tests for assigning and removing project associations

## Dev Notes

- Use service-to-service call to Project Service for validation if projects are in separate service (or shared DB schema in early dev)
- Ensure both task and project belong to same user

## Verification

- Tests confirm successful association and appropriate error cases (403/404).

````