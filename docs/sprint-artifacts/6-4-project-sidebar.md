Title: 6-4 - Project sidebar
Status: ready-for-dev

Summary:
Implement a collapsible project sidebar component that displays the user's projects, supports project selection, quick actions (create project, delete project), and displays project-specific metadata (task count, last updated).

Acceptance criteria:
- Sidebar displays list of user's projects fetched from project-service API.
- Each project shows: name, task count, and optional metadata (e.g., last modified date).
- Clicking a project highlights it and emits an event/callback to filter the main task list.
- "Create Project" button at the bottom opens a modal or inline form.
- Right-click or menu icon on each project shows context menu (view, edit, delete).
- Sidebar can be collapsed/expanded via a toggle button.
- Search/filter box to find projects by name.
- Responsive: on mobile, sidebar is hidden by default and accessed via hamburger menu.

Implementation tasks:
1. Create `src/components/ProjectSidebar.tsx` with project list and selection state.
2. Create `src/components/ProjectItem.tsx` to render individual project with metadata.
3. Create `src/components/ProjectMenu.tsx` for context menu (view, edit, delete).
4. Add modal or inline form for creating a new project (`src/components/CreateProjectModal.tsx`).
5. Integrate API call to fetch projects: `GET /api/v1/projects/`.
6. Add state management for selected project (local state or context).
7. Implement project search/filter using `Array.filter()` and a search input.
8. Style sidebar with Tailwind or CSS (collapsible state, mobile toggle).
9. Add loading and error states (skeleton, error message).
10. Write unit tests for ProjectSidebar, ProjectItem, and project selection logic.

Dev notes:
- Use `useEffect` to fetch projects on component mount and on user changes.
- Selected project should be passed as a prop to TaskList or stored in context for app-wide access.
- For delete/update, optimistically update the UI and revert on error (or refetch).
- Mobile: use CSS media queries or a layout hook to toggle sidebar visibility.

Verification:
- Sidebar displays user's projects without errors.
- Clicking a project highlights it and filters task list.
- Create Project button opens modal and form submission creates project (with API call).
- Project deletion works with confirmation.
- Sidebar collapses on mobile and is accessible via hamburger menu.

