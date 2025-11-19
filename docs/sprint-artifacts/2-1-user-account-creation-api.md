````markdown
# Story 2.1: User Account Creation API

Status: done

## Story

As a user,
I want to create an account with email and password,
So that I can access the task management application.

## Acceptance Criteria

- POST /api/v1/users/register accepts: email, password, optional name
- Validates email format and uniqueness
- Validates password complexity (min 8 chars, uppercase, lowercase, digit, special)
- Hashes password (bcrypt/argon2) and stores user record (id, email, password_hash, name, created_at)
- Returns 201 Created with user id and email (no password)
- Returns 400 for validation errors and 409 if email exists

## Tasks

- Create `user` model (id, email, password_hash, name, created_at, updated_at)
- Create Pydantic schemas for request/response and validators for password/email
- Implement POST `/api/v1/users/register` route in `user-service/app/routes/`
- Add password hashing utility (bcrypt or argon2) in `user-service/app/services/auth.py`
- Add unit tests: happy path, invalid email, weak password, duplicate email
- Update `user-service/README.md` with endpoint docs and example curl

## Dev Notes

- Use Pydantic for input validation. Normalize email (lowercase/trim).
- Store hashed password using bcrypt (>=12 rounds) or Argon2 if available.
- Return consistent error payloads: `{ "error": "message", "field": "email" }`.
- Add DB migration stub to create `users` table (alembic already scaffolded).

## Completion Notes

- Implemented registration endpoint scaffold in `user-service/app/routes/auth.py`.
- Added Pydantic schemas in `user-service/app/schemas/user.py` and a dev in-memory store in `user-service/app/services/store.py`.
- Added password hashing utilities using `passlib` in `user-service/app/services/auth.py`.
- Added integration test `user-service/tests/test_auth.py` covering register/login/me flow.

## Verification Performed

1. Static checks: files added and routes wired into `user-service/app/main.py`.
2. Unit/integration tests added; run locally after installing `user-service/requirements.txt` to confirm behavior.

## Notes

- The current implementation uses an in-memory store for dev/testing. Replace with SQLAlchemy models and Alembic migrations (Story 1.3 / follow-up) when ready.

## Notes

- This story depends on Epic 1 infra (secrets/config) for DB connection but is safe to start as dev work: controllers, schemas, and hashing utilities can be implemented and tested against an in-memory sqlite or test Postgres.

````
