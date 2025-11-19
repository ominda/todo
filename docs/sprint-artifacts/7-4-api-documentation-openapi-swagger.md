Title: 7-4 - API Documentation (OpenAPI / Swagger)
Status: done

Summary:
Create and consolidate API documentation across services using OpenAPI. Ensure a clear single-source reference and examples for frontend and integration work.

Acceptance criteria:
- Each service exposes accurate OpenAPI metadata and examples (`/openapi.json` and UI like `/docs`).
- `docs/api-specification.md` contains consolidated examples for common flows (auth, tasks, projects).
- Document versioning strategy and how breaking changes are communicated.
- Add a small script or Makefile target to fetch and validate all services' OpenAPI specs and check for omissions.

Implementation tasks:
1. Ensure `user-service`, `task-service`, and `project-service` set meaningful `title`, `version`, and `contact` in FastAPI app metadata.
2. Add example request/response bodies to Pydantic schemas where helpful.
3. Create `scripts/collect-openapi.py` (or Makefile target) that hits local dev endpoints and stores `openapi.json` outputs under `docs/openapi/` for review.
4. Update `docs/api-specification.md` with the collected OpenAPI examples and sample curl flows.
5. Add CI validation step that runs the collect/validate script against a local/CI deployment or a mocked schema set.

Implementation notes:
- Added `scripts/collect-openapi.py` to fetch `/openapi.json` from local dev services and store them under `docs/openapi/`.

Verification performed:
- Running the collection requires services to be running locally; script reports failures when services are unreachable.

Dev notes:
- OpenAPI collection in CI may require bringing up services via docker-compose in tests; keep the script optional and documented.
- Use `fastapi.openapi.utils.get_openapi` in tests to compare generated schemas with stored fixtures.

Verification:
- Run the collection script in local dev; confirm `docs/openapi/*.json` are created.
- Check `/docs` UI in each running service and confirm examples show correctly.

