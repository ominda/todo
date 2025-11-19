Title: 5-2 - Progress metrics calculation API
Status: ready-for-dev

Summary:
Provide an API that calculates higher-level progress metrics such as completed task ratio, average lead time, and velocity (optional) for a user or project for a configurable time window.

Acceptance criteria:
- GET /api/v1/metrics/progress returns JSON with keys: `completed_ratio`, `average_lead_time_days`, `window_start`, `window_end`.
- Endpoint accepts `project_id` (optional), `window_days` (optional, default 30) query parameters.
- All time calculations use UTC datetimes and ISO 8601 strings in responses.
- Endpoint returns 200 with sensible zero/empty values when no tasks exist in the window.
- Enforces authentication; returns 401 for anonymous requests.

Implementation tasks:
1. Add an endpoint in `task-service` under `/api/v1/metrics/progress`.
2. Implement helper functions to compute:
   - completed_ratio = completed_tasks / total_tasks
   - average_lead_time_days = average difference between created_at and completed_at for tasks completed within window
3. Add tests covering: calculations with mixed tasks, empty window, and project-scoped results.
4. Add response model `ProgressMetrics` to `task-service/app/schemas/metrics.py`.
5. Document example responses in `docs/api-specification.md`.

Dev notes:
- With the in-memory store, compute lead times by scanning tasks with `completed_at` timestamps. Use `datetime` arithmetic and return floating point days with 2-decimal precision.
- When migrating to SQL, prefer a single DB query using aggregate functions for performance.
- Consider adding caching (TTL ~30s) for expensive queries when usage increases.

Verification:
- Unit tests that assert numeric values (with tolerance) for sample data.
- Manual check via TestClient or curl for a seeded dataset.
