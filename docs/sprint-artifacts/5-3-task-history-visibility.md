Title: 5-3 - Task history visibility
Status: ready-for-dev

Summary:
Implement APIs and storage considerations to surface task history and audit trails so users can see status transitions, edits, and ownership changes for their tasks.

Acceptance criteria:
- Provide an endpoint GET /api/v1/tasks/{task_id}/history that returns an ordered list of historical events for the task.
- Each history item includes: `timestamp`, `actor_id` (nullable for system), `event_type` (created, updated, status_changed, deleted, comment), and `payload` (free-form JSON with details).
- Only project members or the task owner may retrieve task history; unauthorized access returns 403.
- For dev scaffold, history is stored in-memory alongside tasks; for DB-backed stores, a separate `task_history` table with FK to `tasks` is recommended.

Implementation tasks:
1. Extend the in-memory task store in `task-service` to append history events on create/update/delete/status changes.
2. Add route `GET /api/v1/tasks/{task_id}/history` with appropriate auth and authorization (owner or project member).
3. Create Pydantic models for history items and response lists.
4. Add tests: event creation on task lifecycle, retrieval by owner, 403 when another user requests.
5. Document the design and DB migration plan in `docs/database-schema.md` and `docs/api-specification.md`.

Dev notes:
- For now, store history as a list of dicts under each task in the in-memory store; include `timestamp = datetime.utcnow()` for each event.
- When migrating to SQL, create a normalized `task_history` table with columns: id, task_id, actor_id, event_type, payload (JSONB), timestamp.
- Consider retention policy (e.g., TTL or archival) for large volumes of history events.

Verification:
- Unit tests ensure that performing updates emits history entries and that the history endpoint returns the correct chronological list.
- Manual test with TestClient to create task, update status, and retrieve history.
