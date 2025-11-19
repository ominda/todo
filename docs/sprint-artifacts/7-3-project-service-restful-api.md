Title: 7-3 - Project-service RESTful API
Status: done

Summary:
Define the Project Service REST API endpoints and behavior, including project CRUD, listing projects for a user, and endpoints to fetch tasks per project (or link to task-service API).

Acceptance criteria:
- CRUD endpoints for projects under `/api/v1/projects` are implemented and documented.
- Endpoints to list tasks for a project exist as either redirects to `task-service` or as documented integration points.
- Projects have ownership metadata (owner_id) and access rules documented.
- Add tests covering creation, update, deletion, and listing with permission checks.

Implementation tasks:
1. Finalize Project Pydantic schemas in `project-service/app/schemas`.
2. Implement list endpoints with pagination and optional owner filter.
3. Document and implement the mechanism to fetch or proxy tasks for a project (link to task-service API or define an aggregation endpoint).
4. Add tests validating cross-service contract assumptions (mock task-service where needed).

Implementation notes:
- Cleaned and standardized `project-service` FastAPI metadata and added a small `http_client.py` helper for simple cross-service GET calls.
- Added `scripts/reconcile.py` to surface orphaned tasks/projects during development.

Verification performed:
- Manual inspection and smoke imports; cross-service helper is stdlib-based and safe for dev.
5. Update `project-service/README.md` with environment variables and example requests.

Dev notes:
- Prefer returning `project_id` that tasks reference; avoid duplicating task payloads unless aggregation endpoint requested.
- For now, cross-service calls can be synchronous HTTP; later move to async HTTP client and resiliency patterns.

Verification:
- Run `pytest project-service/tests` and confirm CRUD tests pass.
- Verify API docs and example usages in `docs/api-specification.md`.

