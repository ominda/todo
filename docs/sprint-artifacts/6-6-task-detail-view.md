Title: 6-6 - Task detail view
Status: ready-for-dev

Summary:
Implement a detailed task page that displays full task information (title, description, status, priority, due date, tags, project, history), allows in-place editing, and provides action buttons (complete, delete, duplicate).

Acceptance criteria:
- Task detail page navigated via `/tasks/:task_id`.
- Page displays: title, description, status (editable dropdown), priority (editable), due date (date picker), tags (editable chips), project association, creation/update timestamps.
- History section displays chronological list of events (created, status changed, updated, etc.).
- Edit mode: fields become editable; save/cancel buttons appear.
- Status change (e.g., mark as done) triggers a status_changed event in history.
- Quick action buttons: Complete, Delete, Duplicate, Assign (future).
- Comments section (if timeline/audit trail story extends to comments; else defer to later epic).
- Breadcrumb or back button to return to task list or dashboard.
- Responsive on mobile (single-column layout).

Implementation tasks:
1. Create `src/pages/TaskDetail.tsx` page component.
2. Create `src/components/TaskDetailView.tsx` to display task info with edit mode toggle.
3. Create `src/components/HistoryTimeline.tsx` to display task events in chronological order.
4. Create `src/components/EditableField.tsx` generic component for inline field editing.
5. Create `src/components/StatusSelect.tsx` with dropdown for task status.
6. Create `src/components/DatePicker.tsx` wrapper (use react-datepicker or native input; optional).
7. Create `src/components/TagInput.tsx` for editing task tags.
8. Integrate API calls: `GET /api/v1/tasks/:task_id`, `PATCH /api/v1/tasks/:task_id`, `GET /api/v1/tasks/:task_id/history`.
9. Implement action buttons (complete, delete, duplicate with confirmation modals).
10. Add loading, error, and not-found states.
11. Style and make responsive (Tailwind or CSS).

Dev notes:
- Use `useParams()` to get task_id from URL.
- Fetch task and history on component mount.
- Edit mode: clone task state locally; on save, call API and update global state; on cancel, discard changes.
- Status/priority dropdowns can be simple `<select>` or custom component.
- History events: display as timeline with icons and descriptions.
- Quick actions: complete -> set status to "Done" and auto-save; delete -> confirm and call DELETE endpoint; duplicate -> create new task with same data.

Verification:
- Task detail page loads and displays all task info.
- Edit mode works: modify fields and save/cancel.
- History timeline shows events in chronological order.
- Status changes, field edits, and deletions are reflected in history.
- Quick actions (complete, delete, duplicate) work and update the task.
- Page is responsive and works on mobile.

