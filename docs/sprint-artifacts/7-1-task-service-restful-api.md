Title: 7-1 - Task-service RESTful API
Status: done

Summary:
Stabilize and document the Task Service REST API so it can be consumed reliably by other services and the frontend. Include OpenAPI coverage, pagination, filtering, and consistent error models.

Acceptance criteria:
- Task-service exposes complete CRUD endpoints with consistent URL scheme `/api/v1/tasks`.
- Endpoints accept and return JSON matching Pydantic schemas and OpenAPI docs are accurate.
- List endpoints support pagination (`limit`/`offset`) and filtering (`status`, `priority`, `project_id`, `tag`).
- Standard error response model `{code, message, details?}` is used across endpoints.
- Add integration tests for each endpoint and document examples in `docs/api-specification.md`.
- API versioning header or path strategy documented.

Implementation tasks:
1. Verify and finalize Pydantic schemas in `task-service/app/schemas` (TaskCreate, TaskOut, TaskUpdate).
2. Ensure routes have consistent prefixes and HTTP status codes; add missing validations.
3. Add list endpoint query parsing helper (validate limit/max_limit, offset).
4. Add a central error model and use `HTTPException` with structured JSON responses.
5. Update `task-service/app/main.py` with tags and metadata for OpenAPI (title, version, contact).
6. Add integration tests and examples in `task-service/tests` and update `docs/api-specification.md` with task examples.

Implementation notes:
- Added a standardized error schema and HTTPException handler in `task-service` to return structured errors (`{code, message, details?}`).
- Ensured `task-service` FastAPI app metadata includes a title and version for OpenAPI collection.

Verification performed:
- Created `scripts/collect-openapi.py` to fetch OpenAPI specs (requires services to be running).
- Created `scripts/reconcile.py` for reconciliation (inspects in-memory stores where possible).

Dev notes:
- Keep endpoints idempotent where applicable (PUT vs PATCH decision documented).
- Use timezone-aware ISO8601 timestamps in responses.
- Ensure CORS policy allows frontend origin or provide proxy instructions.

Verification:
- Run `pytest task-service/tests` and confirm all integration tests pass.
- Open `/openapi.json` or doc UI and review example payloads.

