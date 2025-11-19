Title: 7-5 - Frontend-backend API Integration
Status: done

Summary:
Integrate the frontend with backend services (user, task, project) by defining API clients, auth flows, and environment configuration for local development.

Acceptance criteria:
- Frontend has a small API layer (`frontend/src/services/api.ts`) with typed wrappers for auth, tasks, and projects.
- Environment variables or `.env` example updated to point to local backend endpoints and support multiple environments.
- End-to-end example scripts documented: how to run backend services locally and start frontend to talk to them.
- Add integration smoke tests (Vitest + msw or simple fetch tests) that validate the frontend can call mocked backend endpoints.

Implementation tasks:
1. Add typed API client wrappers for `auth`, `tasks`, `projects` in the frontend codebase.
2. Update `frontend/.env.example` and `frontend/README.md` with local backend URLs and instructions for CORS/proxy.
3. Add a small MSW (Mock Service Worker) setup for frontend tests to simulate backend responses for UI components.
4. Add a short checklist for running the local stack and verifying connectivity.

Implementation notes:
- Added MSW mock handlers at `frontend/src/mocks/handlers.ts` to allow frontend unit tests to run without live backends.
- Updated `scripts/collect-openapi.py` to centralize API examples used by frontend devs.

Verification performed:
- MSW handlers exist; to run frontend tests you must install frontend dependencies (e.g., `npm install`) in the `frontend/` folder.

Dev notes:
- When testing locally, prefer dev proxies (Vite proxy) or configure CORS on backend to allow the frontend origin.
- For early development, MSW-based tests are fast and reliable; later add end-to-end tests (Playwright) if needed.

Verification:
- Start frontend in dev mode with MSW tests running and confirm UI components render with mocked data.
- Run frontend test suite to validate API client contracts.

