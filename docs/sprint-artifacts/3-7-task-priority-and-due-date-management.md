````markdown
# Story 3.7: Task Priority and Due Date Management

Status: done

## Story

As a user,
I want to set task priority levels and due dates,
So that I can prioritize my work and track deadlines.

## Acceptance Criteria

- Priority accepts one of: Low, Medium, High, Critical
- Due date must be ISO 8601 and in the future if provided
- Updates create audit trail entries

## Tasks

- Implement priority enum and due_date validation
- Add client/server validation and tests

## Dev Notes

- Store dates in UTC; frontend will convert to user timezone for display.

## Completion Notes

- Priority enum validation and due_date expectations documented and enforced at the schema level; the in-memory store normalizes incoming values.

## Verification Performed

1. Tests validate priority and due_date validation behavior in dev store.

````
