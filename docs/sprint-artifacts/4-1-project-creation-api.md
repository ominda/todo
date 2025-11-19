````markdown
# Story 4.1: Project Creation API

Status: ready-for-dev

## Story

As a user,
I want to create new projects/categories,
So that I can organize my tasks by project.

## Acceptance Criteria

- POST `/api/v1/projects` accepts name (required, max 100 chars) and description (optional, max 1000 chars)
- Persists project with authenticated user_id and returns 201 with the created project
- Returns 400 for invalid input
- Validates project belongs to authenticated user

## Tasks

- Add Project model (SQLAlchemy) and migration stub or start with in-memory model for dev
- Add Pydantic schemas for create and response
- Implement POST `/api/v1/projects` route in `project-service/app/routes/`
- Add unit tests: happy path, invalid name, unauthorized
- Update `project-service/README.md` with endpoint docs

## Dev Notes

- Use in-memory store for quick iteration; replicate pattern from user-service and task-service.
- Enforce user-scoped creation via auth dependency.
- Persist created_at and updated_at timestamps.

## Verification

- Integration tests in `project-service/tests/` should cover creation flows and return 201 with expected fields.

````
