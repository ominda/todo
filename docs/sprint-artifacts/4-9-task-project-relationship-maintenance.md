````markdown
# Story 4.9: Task-Project Relationship Maintenance

Status: ready-for-dev

## Story

As a system,
I want to maintain project-task relationships,
So that task organization remains consistent.

## Acceptance Criteria

- Referential integrity is maintained when projects or tasks are deleted or updated
- On project deletion, associated tasks have `project_id` set to null (soft-delete of project)
- On task deletion, relationships are removed or honored per soft-delete semantics

## Tasks

- Add DB constraints or migration notes to ensure referential integrity (SET NULL on project delete)
- Add tests for cascading behavior and data consistency after deletes/updates

## Dev Notes

- Use foreign key constraints with `ON DELETE SET NULL` in production DB schema
- Ensure application-level logic complements DB constraints for eventual consistency

## Verification

- Tests simulate deletes and assert referential behavior and no orphaned relationships.

````