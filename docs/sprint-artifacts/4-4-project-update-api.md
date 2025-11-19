````markdown
# Story 4.4: Project Update API

Status: ready-for-dev

## Story

As a user,
I want to update project information,
So that I can keep project details current.

## Acceptance Criteria

- PATCH `/api/v1/projects/{project_id}` allows updating name and/or description
- Validates input and uniqueness constraints as needed
- Returns 200 with updated project

## Tasks

- Implement PATCH endpoint with ownership checks and partial update semantics
- Add tests for success, invalid input, and forbidden access

## Dev Notes

- Use PATCH semantics (exclude_unset) to avoid overwriting fields.

## Verification

- Tests should validate partial updates and ownership enforcement.

````