Title: 6-1 - Frontend application setup
Status: ready-for-dev

Summary:
Bootstrap a React 18 + TypeScript + Vite frontend application with project structure, build tooling, environment configuration, and a basic health check / landing page that verifies API connectivity.

Acceptance criteria:
- Frontend app builds and runs locally via `npm run dev` on localhost:5173.
- `vite.config.ts` configured with proper TypeScript and module resolution.
- Environment configuration system (e.g., `.env.example`, `config/env.ts`) supports API endpoint configuration.
- Landing page / root route displays app name and basic connectivity status (e.g., "Health: OK" when backend is reachable).
- Build command `npm run build` produces optimized production bundle.
- Project structure: `src/components`, `src/pages`, `src/services`, `src/config`, `src/styles`.

Implementation tasks:
1. Verify Vite project structure in `frontend/` (already scaffolded; check `package.json` and `vite.config.ts`).
2. Add TypeScript `tsconfig.json` with strict mode and path aliases.
3. Create `src/config/env.ts` to read API URLs from environment or defaults (e.g., `http://localhost:8000`).
4. Create `src/services/api.ts` with a basic axios/fetch client for HTTP requests.
5. Create `src/pages/Home.tsx` landing page with health check call to backend `/health` and status display.
6. Update `src/main.tsx` to render the root page.
7. Add npm scripts: `dev`, `build`, `preview`, `type-check`.
8. Add `.env.example` with sample API_URL and other env vars.
9. Write integration test or manual verification script.

Dev notes:
- Assume `frontend/` directory structure exists with `package.json` and basic Vite scaffolding.
- Use a lightweight HTTP client (axios or native fetch). Consider adding react-query for state management in later stories.
- Environment variables should be injected at build time via Vite's `import.meta.env`.
- CORS may need to be handled; configure API routes to allow frontend origin or use a proxy in Vite.

Verification:
- `npm run dev` starts dev server without errors.
- Frontend loads and displays "Health: OK" when API is reachable; graceful error if not.
- `npm run build` completes without warnings.

