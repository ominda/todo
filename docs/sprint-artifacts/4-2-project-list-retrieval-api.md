````markdown
# Story 4.2: Project List Retrieval API

Status: ready-for-dev

## Story

As a user,
I want to view a list of all my projects,
So that I can see all my project organizations.

## Acceptance Criteria

- GET `/api/v1/projects` returns projects for authenticated user
- Includes task count for each project (optional, can be calculated)
- Returns empty array if none
- Only returns authenticated user's projects

## Tasks

- Implement listing route with user-scoped filtering
- Add optional query params for sorting/filtering
- Add tests for list and unauthorized access

## Dev Notes

- Use the dev in-memory store pattern from Epic 3.
- Include task count calculation (can be a simple query or count helper for dev).

## Verification

- Tests should cover listing behavior and user isolation.

````
