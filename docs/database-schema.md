# ToDo - Database Schema

**Author:** Indu
**Date:** 2025-11-16
**Version:** 1.0

---

## Executive Summary

This document defines the database schema for all three microservices. Each service has its own PostgreSQL database with tables specific to its domain.

**Key Principles:**
- **Database per Service**: Each microservice owns its database
- **No Shared Tables**: Services communicate via APIs, not shared databases
- **Data Isolation**: User data clearly separated by user_id
- **Audit Trail**: Task changes tracked in task_history table
- **Soft Deletes**: Deleted records retained with deleted_at timestamp
- **Proper Indexing**: Indexes on frequently filtered columns

---

## 1. User Service Database

### 1.1 Database: users_db

**Purpose:** User authentication and account management

### 1.2 Tables

#### users

Stores user account information and authentication data.

```sql
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  name VARCHAR(100),
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_created_at ON users(created_at);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique user identifier |
| email | VARCHAR(255) | UNIQUE, NOT NULL | User email (login credential) |
| password_hash | VARCHAR(255) | NOT NULL | Hashed password (bcrypt, never plain text) |
| name | VARCHAR(100) | | User's display name |
| created_at | TIMESTAMP | NOT NULL | Account creation timestamp |
| updated_at | TIMESTAMP | NOT NULL | Last profile update timestamp |
| deleted_at | TIMESTAMP | | Soft delete timestamp (NULL if active) |

**Indexes:**

- `idx_users_email`: Fast lookup by email (login performance)
- `idx_users_created_at`: Historical queries and reporting

**Constraints:**
- Email must be unique (prevents duplicate accounts)
- Email and password_hash are required (validate on insert)
- User is considered active if deleted_at IS NULL

**Example Query:**
```sql
-- Login: Find user by email
SELECT id, password_hash FROM users 
WHERE email = 'user@example.com' AND deleted_at IS NULL
LIMIT 1;

-- List all users
SELECT id, email, name, created_at FROM users
WHERE deleted_at IS NULL
ORDER BY created_at DESC;

-- Soft delete user
UPDATE users SET deleted_at = CURRENT_TIMESTAMP
WHERE id = '123e4567-e89b-12d3-a456-426614174000';
```

---

## 2. Task Service Database

### 2.1 Database: tasks_db

**Purpose:** Task management, status tracking, and audit trail

### 2.2 Tables

#### tasks

Core task records with status, priority, due date, and project association.

```sql
CREATE TABLE tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  project_id UUID,
  title VARCHAR(200) NOT NULL,
  description TEXT,
  status VARCHAR(50) NOT NULL DEFAULT 'Not Started',
  priority VARCHAR(50) NOT NULL DEFAULT 'Medium',
  due_date DATE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_project_id ON tasks(project_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_due_date ON tasks(due_date);
CREATE INDEX idx_tasks_created_at ON tasks(created_at);
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique task identifier |
| user_id | UUID | NOT NULL | Owner of the task (user isolation) |
| project_id | UUID | NULLABLE | Associated project (can be null) |
| title | VARCHAR(200) | NOT NULL | Task title/summary |
| description | TEXT | | Detailed task description |
| status | VARCHAR(50) | NOT NULL | Task status (enum: Not Started, In Progress, Blocked, Done) |
| priority | VARCHAR(50) | NOT NULL | Priority level (enum: Low, Medium, High, Critical) |
| due_date | DATE | | Optional deadline |
| created_at | TIMESTAMP | NOT NULL | Creation timestamp |
| updated_at | TIMESTAMP | NOT NULL | Last modification timestamp |
| deleted_at | TIMESTAMP | | Soft delete timestamp (NULL if active) |

**Status Values:**
- `Not Started`: Task hasn't been started
- `In Progress`: Task is actively being worked on
- `Blocked`: Task is blocked and waiting on something
- `Done`: Task is completed

**Priority Values:**
- `Low`: Low priority, can be deferred
- `Medium`: Normal priority
- `High`: High priority, should be completed soon
- `Critical`: Critical priority, needs immediate attention

**Indexes:**

- `idx_tasks_user_id`: Query all tasks for a user
- `idx_tasks_project_id`: Query tasks in a project
- `idx_tasks_status`: Filter tasks by status
- `idx_tasks_due_date`: Sort by due date
- `idx_tasks_created_at`: Sort by creation date
- `idx_tasks_user_status`: Combined for filtering user's tasks by status (optimization)

**Example Query:**
```sql
-- Get all tasks for a user (not deleted)
SELECT id, title, status, priority, due_date, project_id 
FROM tasks 
WHERE user_id = '123e4567-e89b-12d3-a456-426614174000' 
AND deleted_at IS NULL
ORDER BY due_date ASC;

-- Get tasks by status for a user
SELECT id, title, due_date FROM tasks
WHERE user_id = '123e4567-e89b-12d3-a456-426614174000'
AND status = 'In Progress'
AND deleted_at IS NULL;

-- Get tasks in a project
SELECT id, title, status FROM tasks
WHERE project_id = 'proj-123'
AND user_id = '123e4567-e89b-12d3-a456-426614174000'
AND deleted_at IS NULL;

-- Soft delete a task
UPDATE tasks SET deleted_at = CURRENT_TIMESTAMP
WHERE id = 'task-123';
```

---

#### tags

Reusable tags for flexible task categorization.

```sql
CREATE TABLE tags (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(50) NOT NULL UNIQUE,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tags_name ON tags(name);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique tag identifier |
| name | VARCHAR(50) | UNIQUE, NOT NULL | Tag name (normalized: lowercase, trimmed) |
| created_at | TIMESTAMP | NOT NULL | Creation timestamp |

**Notes:**
- Tag names are unique and normalized (lowercase, trimmed, no duplicates)
- Tags are global (not user-specific) for simplicity in MVP
- Tags are only created when first used (lazy creation in task_tags)

**Example Query:**
```sql
-- Find or create a tag
SELECT id FROM tags WHERE name = 'urgent' LIMIT 1;
INSERT INTO tags(name) VALUES ('urgent') ON CONFLICT DO NOTHING;

-- List all tags (with usage count)
SELECT t.id, t.name, COUNT(tt.task_id) as usage_count
FROM tags t
LEFT JOIN task_tags tt ON t.id = tt.tag_id
GROUP BY t.id
ORDER BY usage_count DESC;
```

---

#### task_tags

Many-to-many relationship between tasks and tags.

```sql
CREATE TABLE task_tags (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
  tag_id UUID NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
  UNIQUE(task_id, tag_id)
);

CREATE INDEX idx_task_tags_task_id ON task_tags(task_id);
CREATE INDEX idx_task_tags_tag_id ON task_tags(tag_id);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique relationship identifier |
| task_id | UUID | NOT NULL, FK | Reference to tasks table |
| tag_id | UUID | NOT NULL, FK | Reference to tags table |

**Constraints:**
- UNIQUE(task_id, tag_id): Prevents duplicate tag associations
- CASCADE DELETE: Deleting task automatically removes tag associations
- Foreign key: Ensures referential integrity

**Example Query:**
```sql
-- Get all tags for a task
SELECT t.id, t.name FROM tags t
JOIN task_tags tt ON t.id = tt.tag_id
WHERE tt.task_id = 'task-123'
ORDER BY t.name;

-- Get all tasks with a specific tag
SELECT t.id, t.title FROM tasks t
JOIN task_tags tt ON t.id = tt.task_id
WHERE tt.tag_id = 'tag-456'
AND t.deleted_at IS NULL;

-- Add tags to a task
INSERT INTO task_tags(task_id, tag_id) VALUES 
('task-123', 'tag-456'),
('task-123', 'tag-789');

-- Remove all tags from a task
DELETE FROM task_tags WHERE task_id = 'task-123';
```

---

#### task_history

Audit trail of all task changes (immutable).

```sql
CREATE TABLE task_history (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
  user_id UUID NOT NULL,
  field_name VARCHAR(100) NOT NULL,
  old_value TEXT,
  new_value TEXT,
  change_type VARCHAR(50) NOT NULL,
  timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_task_history_task_id ON task_history(task_id);
CREATE INDEX idx_task_history_timestamp ON task_history(timestamp);
CREATE INDEX idx_task_history_user_id ON task_history(user_id);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique history entry identifier |
| task_id | UUID | NOT NULL, FK | Reference to tasks table |
| user_id | UUID | NOT NULL | User who made the change |
| field_name | VARCHAR(100) | NOT NULL | Field that changed (e.g., "status", "priority", "title") |
| old_value | TEXT | | Previous value (NULL for creation events) |
| new_value | TEXT | | New value |
| change_type | VARCHAR(50) | NOT NULL | Type of change (created, updated, deleted) |
| timestamp | TIMESTAMP | NOT NULL | When change occurred |

**Change Types:**
- `created`: Task was initially created
- `updated`: Task field was modified
- `deleted`: Task was deleted (soft delete)

**Indexes:**

- `idx_task_history_task_id`: Query history for a specific task
- `idx_task_history_timestamp`: Sort by time
- `idx_task_history_user_id`: Query by user who made change

**Notes:**
- Audit trail is append-only (never modified or deleted)
- Records all changes including creation and deletion
- Enables complete task lifecycle tracking

**Example Query:**
```sql
-- Get complete history for a task (newest first)
SELECT id, field_name, old_value, new_value, change_type, timestamp
FROM task_history
WHERE task_id = 'task-123'
ORDER BY timestamp DESC;

-- Get status changes only
SELECT old_value, new_value, timestamp
FROM task_history
WHERE task_id = 'task-123'
AND field_name = 'status'
ORDER BY timestamp DESC;

-- Log a status change
INSERT INTO task_history(task_id, user_id, field_name, old_value, new_value, change_type, timestamp)
VALUES('task-123', 'user-456', 'status', 'Not Started', 'In Progress', 'updated', CURRENT_TIMESTAMP);

-- Get all changes made by a user
SELECT task_id, field_name, old_value, new_value, timestamp
FROM task_history
WHERE user_id = 'user-123'
AND timestamp > CURRENT_TIMESTAMP - INTERVAL '7 days'
ORDER BY timestamp DESC;
```

---

## 3. Project Service Database

### 3.1 Database: projects_db

**Purpose:** Project/category management and organization

### 3.2 Tables

#### projects

Stores projects/categories for task organization.

```sql
CREATE TABLE projects (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  name VARCHAR(100) NOT NULL,
  description TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  deleted_at TIMESTAMP
);

CREATE INDEX idx_projects_user_id ON projects(user_id);
CREATE INDEX idx_projects_name ON projects(name);
CREATE INDEX idx_projects_created_at ON projects(created_at);
```

**Columns:**

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | UUID | PRIMARY KEY | Unique project identifier |
| user_id | UUID | NOT NULL | Owner of the project (user isolation) |
| name | VARCHAR(100) | NOT NULL | Project name/title |
| description | TEXT | | Project description |
| created_at | TIMESTAMP | NOT NULL | Creation timestamp |
| updated_at | TIMESTAMP | NOT NULL | Last modification timestamp |
| deleted_at | TIMESTAMP | | Soft delete timestamp (NULL if active) |

**Indexes:**

- `idx_projects_user_id`: Query all projects for a user
- `idx_projects_name`: Search projects by name
- `idx_projects_created_at`: Sort by creation date

**Example Query:**
```sql
-- Get all projects for a user (not deleted)
SELECT id, name, description, created_at FROM projects
WHERE user_id = '123e4567-e89b-12d3-a456-426614174000'
AND deleted_at IS NULL
ORDER BY created_at DESC;

-- Find project by name
SELECT id FROM projects
WHERE user_id = '123e4567-e89b-12d3-a456-426614174000'
AND name = 'Q4 Goals'
AND deleted_at IS NULL;

-- Soft delete a project
UPDATE projects SET deleted_at = CURRENT_TIMESTAMP
WHERE id = 'proj-123'
AND user_id = 'user-123';

-- Check if project exists and belongs to user
SELECT id FROM projects
WHERE id = 'proj-123'
AND user_id = 'user-123'
AND deleted_at IS NULL;
```

---

## 4. Data Relationships

### 4.1 Entity Relationship Diagram (ERD)

**User Service:**
```
users
  ├─ id (PK)
  ├─ email
  ├─ password_hash
  └─ ...
```

**Task Service:**
```
users (reference only - no FK, different DB)
  └─ id

tasks
  ├─ id (PK)
  ├─ user_id (references users.id via API)
  ├─ project_id (loose reference to Project Service)
  ├─ title
  ├─ description
  ├─ status
  ├─ priority
  ├─ due_date
  ├─ ...
  └─ deleted_at

task_tags (M:M relationship)
  ├─ task_id (FK → tasks.id)
  └─ tag_id (FK → tags.id)

tags
  ├─ id (PK)
  ├─ name (UNIQUE)
  └─ created_at

task_history (audit trail)
  ├─ task_id (FK → tasks.id)
  ├─ user_id (references users.id via API)
  ├─ field_name
  ├─ old_value
  ├─ new_value
  ├─ change_type
  └─ timestamp
```

**Project Service:**
```
projects
  ├─ id (PK)
  ├─ user_id (references users.id via API)
  ├─ name
  ├─ description
  └─ deleted_at
```

### 4.2 Cross-Service References

**Task Service → Project Service:**
- Task.project_id references Project.id
- Loose reference (no FK): Task Service validates project exists via Project Service API
- Allows independent database changes
- Handles cascade delete via API (Task Service receives delete event, clears project_id)

**Task Service ← Project Service:**
- Project.id referenced from Task.project_id
- Project Service doesn't directly reference Task Service

**Both Services → User Service:**
- user_id column in tasks and projects
- Reference to User Service (no FK, validated via API)
- Ensures user isolation

---

## 5. Data Isolation Patterns

### 5.1 User Isolation

**Pattern:** All queries filter by user_id

**Task Service Example:**
```sql
-- Always include user_id in WHERE clause
SELECT * FROM tasks 
WHERE user_id = $1 
AND id = $2;

-- Prevent cross-user access
SELECT * FROM tasks
WHERE id = $1
-- Missing user_id filter would be a security bug!
```

**Project Service Example:**
```sql
-- Always include user_id
SELECT * FROM projects
WHERE user_id = $1
AND id = $2;
```

**Implementation Guidelines:**
- User context (user_id) comes from decoded JWT token
- All repository/DAO methods receive user_id parameter
- Never build queries without user_id filter
- Use parameterized queries (prevent SQL injection)

---

## 6. Indexing Strategy

### 6.1 Indexing Rules

**Create indexes for:**
1. Columns used in WHERE clauses (filtering)
2. Columns used in JOIN conditions (relationships)
3. Columns used in ORDER BY (sorting)
4. Columns used in GROUP BY (aggregation)

**Index Examples:**

```sql
-- User lookup (login)
CREATE INDEX idx_users_email ON users(email);

-- Task filtering
CREATE INDEX idx_tasks_user_id ON tasks(user_id);
CREATE INDEX idx_tasks_status ON tasks(status);
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status); -- composite

-- Project lookup
CREATE INDEX idx_projects_user_id ON projects(user_id);
```

### 6.2 Performance Targets

- User login query: < 5ms
- Task list query (100 tasks): < 100ms
- Status distribution query: < 50ms
- Complex queries with joins: < 200ms

---

## 7. Query Examples

### 7.1 Common Queries

**Task Creation:**
```sql
INSERT INTO tasks (id, user_id, title, status, priority, created_at, updated_at)
VALUES (gen_random_uuid(), $1, $2, 'Not Started', 'Medium', CURRENT_TIMESTAMP, CURRENT_TIMESTAMP);
```

**Task Status Update:**
```sql
UPDATE tasks 
SET status = $1, updated_at = CURRENT_TIMESTAMP 
WHERE id = $2 AND user_id = $3;

-- Log change
INSERT INTO task_history (task_id, user_id, field_name, old_value, new_value, change_type, timestamp)
VALUES ($2, $3, 'status', $4, $1, 'updated', CURRENT_TIMESTAMP);
```

**Task List with Status Distribution:**
```sql
-- Get task counts by status
SELECT status, COUNT(*) as count
FROM tasks
WHERE user_id = $1 AND deleted_at IS NULL
GROUP BY status;

-- Calculate completion percentage
SELECT 
  COUNT(*) as total,
  SUM(CASE WHEN status = 'Done' THEN 1 ELSE 0 END) as completed,
  ROUND(100.0 * SUM(CASE WHEN status = 'Done' THEN 1 ELSE 0 END) / COUNT(*), 1) as percentage
FROM tasks
WHERE user_id = $1 AND deleted_at IS NULL;
```

**Task with Tags:**
```sql
-- Get task with its tags
SELECT 
  t.id, t.title, t.status, t.priority,
  ARRAY_AGG(tag.name) as tags
FROM tasks t
LEFT JOIN task_tags tt ON t.id = tt.task_id
LEFT JOIN tags tag ON tt.tag_id = tag.id
WHERE t.id = $1 AND t.user_id = $2 AND t.deleted_at IS NULL
GROUP BY t.id;
```

**Project with Task Count:**
```sql
-- Get projects with task count
SELECT 
  p.id, p.name, p.description,
  COUNT(t.id) as task_count
FROM projects p
LEFT JOIN tasks t ON p.id = t.project_id AND t.deleted_at IS NULL
WHERE p.user_id = $1 AND p.deleted_at IS NULL
GROUP BY p.id
ORDER BY p.created_at DESC;
```

---

## 8. Database Migration Strategy

### 8.1 Alembic Configuration

Each service uses Alembic for database schema versioning and migrations.

**Migration Workflow:**

```bash
# Generate migration (creates empty migration file)
alembic revision --autogenerate -m "Add task_history table"

# Review migration file
# - Check generated SQL
# - Adjust if needed

# Apply migrations
alembic upgrade head

# Rollback (if needed)
alembic downgrade -1
```

**Migration Folder Structure:**
```
task-service/
  alembic/
    versions/
      001_initial_schema.py
      002_add_task_history.py
      ...
    env.py
    script.py.mako
  alembic.ini
```

### 8.2 Migration Best Practices

- One migration per schema change
- Always test migrations (up and down)
- Avoid breaking changes in production
- Include rollback logic
- Document reasons for changes

---

## 9. Backup and Recovery

### 9.1 Backup Strategy

**PostgreSQL Backups:**

```bash
# Full backup
pg_dump -U postgres todo_tasks_db > backup_tasks_$(date +%Y%m%d).sql

# Compressed backup
pg_dump -U postgres -Fc todo_tasks_db > backup_tasks_$(date +%Y%m%d).dump

# Restore from backup
psql -U postgres todo_tasks_db < backup_tasks_20251116.sql
```

**Kubernetes Backup:**
- PersistentVolume snapshots (handled by Kubernetes)
- Regular automated backups (configuration in Kubernetes)
- Restore procedures documented

---

## 10. Schema Validation

### 10.1 Data Types

**UUIDs:**
- Use `UUID` type for all primary keys
- Generated with `gen_random_uuid()` (PostgreSQL 13+)

**Text:**
- `VARCHAR(n)`: For fixed-length strings (email, status, priority)
- `TEXT`: For variable-length content (descriptions, comments)

**Timestamps:**
- `TIMESTAMP`: For all date/time fields
- Use `DEFAULT CURRENT_TIMESTAMP` for auto-population
- Store in UTC, convert for display

**Enums:**
- Stored as VARCHAR for flexibility
- Validated at application level
- Can migrate to PostgreSQL ENUM type in future

---

## References

**Related Documents:**
- `architecture.md` - System architecture overview
- `epics.md` - Feature requirements that drive schema design
- `PRD.md` - Product requirements

**PostgreSQL Documentation:**
- Data Types: https://www.postgresql.org/docs/current/datatype.html
- Indexes: https://www.postgresql.org/docs/current/indexes.html
- Transactions: https://www.postgresql.org/docs/current/tutorial-transactions.html

---

_This database schema document provides the data model for all three services._

_Schema changes should be implemented via Alembic migrations and tested thoroughly._
