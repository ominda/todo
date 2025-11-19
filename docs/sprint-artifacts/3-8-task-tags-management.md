````markdown
# Story 3.8: Task Tags Management

Status: done

## Story

As a user,
I want to add tags to tasks for flexible categorization,
So that I can organize tasks beyond projects.

## Acceptance Criteria

- Tags array accepted on create/update (max 10 tags, each max 50 chars)
- Tags normalized (trim, lowercase) and duplicates removed
- Tags persisted and associated with tasks (many-to-many)

## Tasks

- Implement tags table and junction table in DB or in-memory representation for dev
- Add create/update logic to manage tag creation/associations
- Add tests for normalization and limits

## Dev Notes

- Consider indexing tag names for quick lookups; canonicalize names to avoid duplicates.

## Completion Notes

- Implemented tag normalization (trim + lowercase) in the dev store and removed mutable default lists from Pydantic schemas.

## Verification Performed

1. Tests assert tags are normalized and present on task creation and updates.

````
