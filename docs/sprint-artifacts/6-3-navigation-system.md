Title: 6-3 - Navigation system
Status: ready-for-dev

Summary:
Establish a robust navigation structure using react-router v6 including route guards (public, protected), navigation hooks, and a consistent app shell that persists across page transitions (e.g., sidebar, top bar).

Acceptance criteria:
- App has public routes (login, register, landing) and protected routes (dashboard, tasks, projects).
- Protected routes redirect to login if user is not authenticated (token missing or invalid).
- Navigation between pages preserves app shell (sidebar, top bar) without full page reload.
- Browser back/forward buttons work correctly.
- Deep links (e.g., `/dashboard?project=p1`) are supported.
- Route transitions show loading state or skeleton screens (optional but recommended).

Implementation tasks:
1. Create `src/types/auth.ts` with user and auth state types.
2. Create `src/context/AuthContext.tsx` to manage auth state globally (or use a state manager).
3. Create `src/hooks/useAuth.ts` to access auth context.
4. Create `src/components/ProtectedRoute.tsx` guard component for protected routes.
5. Update `src/App.tsx` to define all routes (login, register, dashboard, tasks, projects, 404).
6. Create `src/layouts/AppShell.tsx` wrapper for authenticated pages (sidebar, top bar).
7. Add `src/pages/Login.tsx` and `src/pages/Register.tsx` (UI only; integration in later story).
8. Add `src/pages/NotFound.tsx` (404).
9. Implement route transitions with loading indicator or fade effect.
10. Add unit tests for ProtectedRoute and navigation flow.

Dev notes:
- Use react-router v6 `<BrowserRouter>`, `<Routes>`, `<Route>`, `useNavigate`, `useParams`, `useSearchParams`.
- Auth context should store user info, token, and loading state.
- ProtectedRoute checks if user is authenticated; if not, redirects to login with return URL for post-login redirect.
- Optional: use TanStack Router for more advanced routing features.

Verification:
- Unauthenticated user accessing `/dashboard` redirects to login.
- After login, user is redirected back to `/dashboard` (or configured landing page).
- All routes are accessible and do not produce console errors.
- Deep links work (e.g., `/dashboard?project=p1` maintains state).

