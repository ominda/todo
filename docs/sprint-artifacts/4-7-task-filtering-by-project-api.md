````markdown
# Story 4.7: Task Filtering by Project API

Status: ready-for-dev

## Story

As a user,
I want to view tasks filtered by project,
So that I can see all tasks for a specific project.

## Acceptance Criteria

- GET `/api/v1/tasks?project_id={project_id}` filters tasks by project for the authenticated user
- Returns 200 with array of tasks for that project
- Validates project exists and belongs to the authenticated user

## Tasks

- Extend task list endpoint to support `project_id` filter and validation
- Add tests for filtering behavior and incorrect project access

## Dev Notes

- Use database indexes on project_id for performance in production; dev store should mimic behavior.

## Verification

- Tests confirm filtering returns tasks only for the requested project.

````