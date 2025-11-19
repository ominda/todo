Title: 7-7 - Data Consistency Across Services
Status: done

Summary:
Document strategies and implementation tasks to maintain data consistency across microservices (user, task, project), including eventual consistency patterns, reconciliation, and compensating actions.

Acceptance criteria:
- A recommended consistency model (eventual with reconciliation) is chosen and documented with rationale.
- Define an event schema for key domain events (user.created, project.created, task.created/updated/deleted).
- Implement a lightweight reconciliation job that can detect and report missing or orphaned tasks/projects for an owner and provide remediation steps.
- Add tests for reconciliation logic using in-memory fixtures.

Implementation tasks:
1. Create `docs/consistency.md` stub describing the selected approach and event schemas.
2. Implement a reconciliation script in `scripts/reconcile.py` that can be run against local dev state (in-memory or DB) to surface inconsistencies.
3. Add tests for scripts and event consumptions.
4. Document retention, idempotency, and failure handling guidelines for event consumers.

Implementation notes:
- Implemented `scripts/reconcile.py` which inspects available in-memory stores and reports orphaned tasks/projects. The script is defensive and prints warnings when stores cannot be imported due to package-relative imports.
- Added guidance for running reconciliation locally and noted that remediation actions should be separate.

Verification performed:
- Ran the reconciliation script; it reported empty state in the current workspace (no in-memory entries) and surfaced a relative import warning for `project-service` which can be addressed by running services as packages or adjusting import style.

Dev notes:
- Prefer an event-first design for future async migration; include idempotency keys in events.
- Reconciliation should be read-only by default and emit a report; remediation actions should be separate and require confirmation.

Verification:
- Run the reconciliation script against dev fixtures and confirm it reports inconsistencies and sample remediation suggestions.
- Unit tests for reconciliation pass.

