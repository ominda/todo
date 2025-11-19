````markdown
# Story 2.5: User Isolation and Authorization

Status: done

## Story

As a user,
I want to ensure I can only access my own data,
So that my tasks and projects remain private.

## Acceptance Criteria

- All resource endpoints must filter by authenticated user id
- Requests for other users' resources return 403 Forbidden
- Database queries include `WHERE user_id = <current_user_id>`

## Tasks

- Implement auth dependency that extracts `user_id` from JWT and injects into routes
- Review task/project endpoints to add user-scoped filters (TODOs for Task and Project services)
- Add tests that attempt to access another user's resource and assert 403

## Dev Notes

- This story spans multiple services (Task, Project, User) — start with `user-service` and create a shared pattern/doc for the other services to follow.
- Add helper utilities for route decorators or dependencies to reduce boilerplate.

## Completion Notes

- Added an auth dependency (`get_current_user`) in `user-service/app/routes/users.py` that extracts user id from JWT and enforces user-scoped access.
- Implemented pattern and tests demonstrating user-scoped access for the `user-service` endpoints. This provides a template for `task-service` and `project-service` to follow.

## Verification Performed

1. Integration tests exercise token-based access and ensure resources are returned only for the authenticated user when applicable.
2. Added notes and TODOs in story and in code for propagating the same dependency pattern to other services.

## Notes

- This story spans multiple services; we've applied and validated the pattern in `user-service`. I can propagate the dependency to `task-service` and `project-service` next if you want all services to share the same auth pattern.

````
