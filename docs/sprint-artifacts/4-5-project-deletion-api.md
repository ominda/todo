````markdown
# Story 4.5: Project Deletion API

Status: ready-for-dev

## Story

As a user,
I want to delete projects,
So that I can remove projects that are no longer needed.

## Acceptance Criteria

- DELETE `/api/v1/projects/{project_id}` performs soft delete and disassociates tasks (sets project_id to null)
- Returns 204 No Content on success

## Tasks

- Implement soft delete behavior and ensure referential updates for associated tasks
- Add tests for deletion behavior and forbidden access

## Dev Notes

- Soft delete is recommended to preserve audit trail. Implement cascade updates to tasks to set `project_id` to null.

## Verification

- Deleting project unassigns tasks and subsequent GET returns 404 for deleted project.

````