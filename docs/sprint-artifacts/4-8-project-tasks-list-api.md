````markdown
# Story 4.8: Project Tasks List API

Status: ready-for-dev

## Story

As a user,
I want to view all tasks for a specific project,
So that I can see all work items in that project.

## Acceptance Criteria

- GET `/api/v1/projects/{project_id}/tasks` returns tasks for the project belonging to the authenticated user
- Returns empty array if none

## Tasks

- Implement endpoint in Project Service or Task Service (preferably Task Service to avoid cross-service joins)
- Add tests for retrieval and ownership enforcement

## Dev Notes

- Prefer Task Service implementation that queries tasks by project_id (ensures single-service responsibility).

## Verification

- Tests should assert returned tasks belong to project and user.

````