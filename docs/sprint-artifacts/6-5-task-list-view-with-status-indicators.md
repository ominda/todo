Title: 6-5 - Task list view with status indicators
Status: ready-for-dev

Summary:
Implement a comprehensive task list view with status badges (color-coded), priority indicators, due date display, and task row interactions (click to detail, inline actions like quick-complete).

Acceptance criteria:
- Task list displays all user's tasks (or filtered by project/status as per dashboard).
- Each task row shows: title, status (color-coded badge), priority (icon or label), due date, and tags.
- Status badges are color-coded: "Not Started" (gray), "In Progress" (blue), "Done" (green), etc.
- Priority icons: "High" (red), "Medium" (yellow), "Low" (green).
- Overdue tasks are highlighted (e.g., orange border or red text).
- Clicking a task row navigates to task detail page.
- "Quick actions" on hover or right-click: mark as done, edit, delete, assign (if multi-user in future).
- Task list is sortable by status, priority, due date, creation date.
- Loading state shows skeleton rows; empty state shows encouraging message.

Implementation tasks:
1. Create `src/components/TaskList.tsx` to render task rows.
2. Create `src/components/TaskRow.tsx` to display individual task with status, priority, metadata.
3. Create `src/components/StatusBadge.tsx` for color-coded status display.
4. Create `src/components/PriorityIcon.tsx` for priority visual indicator.
5. Add sorting logic: `useState` for sort field and order; sort tasks before rendering.
6. Integrate API call: `GET /api/v1/tasks?status=...&priority=...&project_id=...&sort=...`.
7. Add pagination or infinite scroll (optional; defer to later if time-constrained).
8. Implement quick actions (inline or via context menu): mark done, delete, edit.
9. Add hover states and transitions for better UX.
10. Style with Tailwind or CSS; ensure responsive table layout on mobile (horizontal scroll or card view).

Dev notes:
- Task list should accept props: `tasks`, `onTaskClick`, `onTaskUpdate`, `selectedProject`, `filters`.
- Use `new Date()` to calculate if due date is overdue.
- Quick actions can optimistically update UI; refetch on success or revert on error.
- On mobile, consider switching to card layout instead of table for better usability.

Verification:
- Task list displays tasks with correct status badges, priorities, and due dates.
- Sorting by different fields reorders the list.
- Clicking a task navigates to detail page.
- Quick actions (e.g., mark done) update task state in UI.
- Overdue tasks are visually highlighted.
- Empty state and loading states display correctly.

