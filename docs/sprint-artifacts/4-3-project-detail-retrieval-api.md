````markdown
# Story 4.3: Project Detail Retrieval API

Status: ready-for-dev

## Story

As a user,
I want to view detailed information for a specific project,
So that I can see project details and associated tasks.

## Acceptance Criteria

- GET `/api/v1/projects/{project_id}` returns project information for authenticated user's project
- Returns 404 if not found, 403 if belongs to another user

## Tasks

- Implement detail endpoint with authorization checks
- Add tests for found, not found, and forbidden cases

## Dev Notes

- Optionally include a list or count of tasks in response; keep response small for performance.

## Verification

- Tests should confirm ownership enforcement and returned fields.

````