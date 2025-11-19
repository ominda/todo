````markdown
# Story 2.4: User Profile Management API

Status: done

## Story

As a user,
I want to update my profile information,
So that I can keep my account details current.

## Acceptance Criteria

- GET `/api/v1/users/me` returns id, email, name, created_at, updated_at for authenticated user
- PATCH/PUT `/api/v1/users/me` allows updating name and optionally email with validation and uniqueness checks
- Returns 200 with updated profile on success

## Tasks

- Implement `GET /api/v1/users/me` route using auth dependency to extract user id
- Implement `PATCH /api/v1/users/me` route with validation and uniqueness checks for email
- Add Pydantic schemas for response and update payloads
- Add tests: view profile, update name, update email conflict

## Dev Notes

- Email changes should ideally require email verification — for MVP, perform uniqueness check and update; add TODO for verification step.
- Ensure endpoints use auth dependency and enforce user-scoped access.

## Completion Notes

- Implemented `GET /api/v1/users/me` and `PATCH /api/v1/users/me` scaffolding using the auth dependency and in-memory store.
- Added minimal uniqueness check for email updates and returned appropriate 409 conflict responses.

## Verification Performed

1. Integration test (`user-service/tests/test_auth.py`) covers successful retrieval of `me` after login.
2. Email uniqueness is checked when updating profile; further verification should be performed after DB migration.

## Notes

- Full email change flows (verification emails) are out-of-scope for MVP and are documented as a follow-up.

````
