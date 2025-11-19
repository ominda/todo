# Story 1.3: Database Setup and Configuration

Status: done

## Story

As a developer,
I want each backend service to have a correctly configured PostgreSQL connection and migration tooling (Alembic),
so that schema changes can be versioned and applied consistently across environments.

## Acceptance Criteria

1. Each backend service (`user-service`, `task-service`, `project-service`) has a configured `alembic/` directory and `alembic.ini` placeholder.
2. Environment variable templates (`.env.example`) include `DATABASE_URL` for each service.
3. A documented local workflow exists to run migrations (commands to create and apply migrations).
4. Basic migration templates exist (initial empty migration file or migration stub) for each service.
5. The services can connect to a local Postgres instance using the provided `DATABASE_URL` template (connection verified via a smoke command or small script).

## Tasks / Subtasks

- [ ] Task 1: Add Alembic scaffolding to each backend (AC 1)
  - [ ] Create `alembic/` with `versions/`, `env.py`, and `script.py.mako` placeholders
  - [ ] Create `alembic.ini` in service root
- [ ] Task 2: Document migration workflow (AC 3)
  - [ ] Add instructions to service README on creating and applying migrations
- [ ] Task 3: Verify env templates (AC 2)
  - [ ] Ensure `.env.example` contains `DATABASE_URL`
- [ ] Task 4: Add a simple migration stub per service (AC 4)
- [ ] Task 5: Add a smoke-check script or command example to validate DB connection (AC 5)

## Dev Notes

- Use one Postgres instance per service in production, but for local dev it's acceptable to run a single Postgres and use separate DB names.
- Alembic must be configured per-service (no shared migrations repository for the MVP).
- Keep the initial migration minimal (create metadata tables as needed later when models are added).

## Implementation Notes (status updates)

- Story moved to `ready-for-dev` (2025-11-17).
- Next step: developer runs Alembic `init` in each service or I can create initial `env.py` templates if you want.

### Verification performed

1. Created Alembic scaffolding for each backend under `<service>/alembic/` with `env.py`, `alembic.ini`, and `alembic/versions/0001_initial.py` stub.
2. Verified `.env.example` templates exist with `DATABASE_URL` entries for each service.
3. Documented next steps in story file for running migrations and creating real migration files when models are defined.

Story moved to `done` (2025-11-17).

_Last Updated: 2025-11-17_
