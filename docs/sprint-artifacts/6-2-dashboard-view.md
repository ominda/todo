Title: 6-2 - Dashboard view
Status: ready-for-dev

Summary:
Implement the main dashboard page that displays task overview, project sidebar/list, and key metrics (task counts, completion status, recent activity). This is the primary user-facing interface after login.

Acceptance criteria:
- Dashboard route `/dashboard` requires authentication; redirects to login if not authenticated.
- Left sidebar displays user's projects (fetched from project-service API).
- Main area shows task list with filtering options (status, priority, project).
- Top bar displays logged-in user's name and logout button.
- Metrics section shows task distribution (count by status) and progress widget.
- Clicking a project in the sidebar filters task list to that project.
- Task list is paginated or uses infinite scroll; responsive on mobile.

Implementation tasks:
1. Create `src/pages/Dashboard.tsx` component with layout skeleton.
2. Create `src/components/ProjectSidebar.tsx` to list and select projects.
3. Create `src/components/TaskList.tsx` to display tasks (initially with mock data or from API).
4. Create `src/components/MetricsWidget.tsx` to show status distribution and progress.
5. Create `src/components/TopBar.tsx` with user name, logout button, and theme toggle (optional).
6. Add route `/dashboard` in `src/App.tsx` with protected route wrapper.
7. Integrate API calls: fetch projects, tasks, metrics from backend services.
8. Add loading and error states for each data fetch.
9. Write unit tests for ProjectSidebar, TaskList, MetricsWidget.
10. Add responsive styles (CSS or Tailwind).

Dev notes:
- Use react-router v6 for routing and `useNavigate` for navigation.
- Use react-query or TanStack Query for data fetching and caching (setup in later story if not already done).
- For now, use local component state (`useState`) for selected project and filters; consider context or state manager in later stories.
- Mock API responses during development; integrate with real backend in 7-5.

Verification:
- Dashboard loads after login; displays user name, project sidebar, task list, metrics.
- Clicking a project filters the task list.
- Logout button navigates to login page.
- Responsive layout works on desktop and tablet.

