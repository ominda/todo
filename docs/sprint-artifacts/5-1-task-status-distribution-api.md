Title: 5-1 - Task status distribution API
Status: ready-for-dev

Summary:
Provide an API endpoint that returns the distribution of tasks by status (e.g., todo, in-progress, done) for a given user and optionally scoped to a project. This will power dashboard widgets showing counts and percentages.

Acceptance criteria:
- GET /api/v1/metrics/status-distribution returns a JSON object with counts per status for the authenticated user.
- The endpoint accepts an optional query parameter `project_id` to scope results to a specific project.
- Response includes total task count and percentages per status.
- Endpoint returns 200 and an empty distribution (zeros) when user has no tasks or project has no tasks.
- Endpoint enforces authentication and returns 401 for unauthenticated requests.

Implementation tasks:
1. Add a `metrics` router in `task-service` (e.g., `app/routes/metrics.py`).
2. Implement service-level function `compute_status_distribution(user_id, project_id=None)` in `task-service/app/services/store.py` (or metrics service) that queries tasks and aggregates counts.
3. Add Pydantic response model `StatusDistribution` with counts and percentages.
4. Wire the route under `/api/v1/metrics/status-distribution` with JWT-based auth dependency.
5. Add unit tests: happy path with mixed tasks, project-scoped path, and unauthenticated 401.
6. Document endpoint in `docs/api-specification.md` and add a short example response.

Dev notes:
- For the dev scaffold (in-memory store), implement aggregation by iterating tasks in the in-memory store and counting by normalized status strings.
- When switching to DB-backed storage, implement aggregation using a GROUP BY query for efficiency.
- Use the same auth dependency used by `task-service` to extract `user_id` from JWT.
- Status values should be normalized (lowercase) and validated against the enum used by Task model.

Verification:
- Unit tests pass showing correct counts and percentages.
- Manual curl example: authenticated GET returns expected JSON.
