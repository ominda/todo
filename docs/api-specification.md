# ToDo - API Specification

**Author:** Indu
**Date:** 2025-11-16
**Version:** 1.0

---

## Executive Summary

This document defines the complete REST API specification for the ToDo application. It includes:
- User Service API (authentication and account management)
- Task Service API (task operations and status tracking)
- Project Service API (project management)

All APIs follow RESTful conventions with JSON request/response format and proper HTTP status codes.

---

## API Standards

### Request/Response Format

**Base URL:**
- Development: `http://localhost:8001` (Task Service), etc.
- Production: `https://api.example.com`

**Headers:**
```
Content-Type: application/json
Accept: application/json
Authorization: Bearer <jwt_token>  (required for protected endpoints)
```

**Request Format:**
```json
{
  "field": "value"
}
```

**Success Response Format (200-201):**
```json
{
  "data": { /* actual response data */ },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response Format (4xx-5xx):**
```json
{
  "data": null,
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": [
      {
        "field": "title",
        "message": "Title is required"
      }
    ]
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

### HTTP Status Codes

| Code | Meaning | Use Case |
|------|---------|----------|
| 200 | OK | Successful GET, PATCH request |
| 201 | Created | Successful POST request |
| 204 | No Content | Successful DELETE request |
| 400 | Bad Request | Invalid input, validation error |
| 401 | Unauthorized | Missing/invalid authentication token |
| 403 | Forbidden | Authenticated but no permission (e.g., accessing another user's resource) |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Unique constraint violated (e.g., email already exists) |
| 500 | Internal Server Error | Server error, not client's fault |
| 503 | Service Unavailable | Service temporarily unavailable |

### Authentication

**JWT Token Format:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Token Contents (decoded):**
```json
{
  "sub": "user_id_uuid",
  "exp": 1700000000,
  "iat": 1699913600
}
```

**Token Validation:**
- Check signature with secret key
- Check expiration time
- Extract user_id from `sub` claim

---

## 1. User Service API

**Base URL:** `{service-url}/api/v1`

**Port:** 8002

### 1.1 User Registration

**Endpoint:** `POST /users/register`

**Purpose:** Create a new user account with email and password

**Authentication:** None required

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "name": "John Doe"
}
```

**Request Validation:**
- `email`: Required, valid email format (RFC 5322), max 255 characters, unique
- `password`: Required, min 8 chars, at least 1 uppercase, 1 lowercase, 1 number, 1 special character
- `name`: Optional, max 100 characters

**Success Response (201 Created):**
```json
{
  "data": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2025-11-16T10:30:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (400 Bad Request - Validation):**
```json
{
  "data": null,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Validation failed",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      },
      {
        "field": "password",
        "message": "Password must contain at least one special character"
      }
    ]
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (409 Conflict - Email Exists):**
```json
{
  "data": null,
  "error": {
    "code": "EMAIL_ALREADY_EXISTS",
    "message": "Email address is already registered",
    "details": [
      {
        "field": "email",
        "message": "Email already in use"
      }
    ]
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 1.2 User Login

**Endpoint:** `POST /auth/login`

**Purpose:** Authenticate user and receive JWT token

**Authentication:** None required

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Request Validation:**
- `email`: Required, valid email format
- `password`: Required, non-empty

**Success Response (200 OK):**
```json
{
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "Bearer",
    "expires_in": 86400,
    "user": {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "email": "user@example.com",
      "name": "John Doe"
    }
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (401 Unauthorized - Invalid Credentials):**
```json
{
  "data": null,
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Invalid email or password",
    "details": []
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 1.3 User Logout

**Endpoint:** `POST /auth/logout`

**Purpose:** End user session and invalidate token

**Authentication:** Required (JWT token)

**Request Body:** Empty

**Success Response (200 OK):**
```json
{
  "data": {
    "message": "Logged out successfully"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (401 Unauthorized - Invalid Token):**
```json
{
  "data": null,
  "error": {
    "code": "INVALID_TOKEN",
    "message": "Token is invalid or expired",
    "details": []
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 1.4 Get Current User

**Endpoint:** `GET /users/me`

**Purpose:** Retrieve current authenticated user's profile

**Authentication:** Required (JWT token)

**Request Body:** None

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "user@example.com",
    "name": "John Doe",
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T10:30:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (401 Unauthorized):**
```json
{
  "data": null,
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Authentication token required",
    "details": []
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 1.5 Update User Profile

**Endpoint:** `PATCH /users/me`

**Purpose:** Update current user's profile information

**Authentication:** Required (JWT token)

**Request Body:**
```json
{
  "name": "Jane Doe",
  "email": "newemail@example.com"
}
```

**Request Validation:**
- `name`: Optional, max 100 characters
- `email`: Optional, unique, valid format (if provided)

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "newemail@example.com",
    "name": "Jane Doe",
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T11:00:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

**Error Response (409 Conflict - Email Exists):**
```json
{
  "data": null,
  "error": {
    "code": "EMAIL_ALREADY_EXISTS",
    "message": "Email address is already in use",
    "details": [
      {
        "field": "email",
        "message": "Email already registered"
      }
    ]
  },
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

## 2. Task Service API

**Base URL:** `{service-url}/api/v1`

**Port:** 8001

### 2.1 Create Task

**Endpoint:** `POST /tasks`

**Purpose:** Create a new task

**Authentication:** Required (JWT token)

**Request Body:**
```json
{
  "title": "Complete Q4 Planning",
  "description": "Prepare quarterly planning document and schedule meetings",
  "status": "Not Started",
  "priority": "High",
  "due_date": "2025-12-15",
  "project_id": "proj-123",
  "tags": ["planning", "urgent"]
}
```

**Request Validation:**
- `title`: Required, min 1, max 200 characters
- `description`: Optional, max 5000 characters
- `status`: Optional, must be one of: "Not Started", "In Progress", "Blocked", "Done" (default: "Not Started")
- `priority`: Optional, must be one of: "Low", "Medium", "High", "Critical" (default: "Medium")
- `due_date`: Optional, ISO 8601 format (YYYY-MM-DD), must be future date
- `project_id`: Optional, must be valid UUID, must exist if provided
- `tags`: Optional, array of strings, max 10 tags, each max 50 characters

**Success Response (201 Created):**
```json
{
  "data": {
    "id": "task-123",
    "title": "Complete Q4 Planning",
    "description": "Prepare quarterly planning document and schedule meetings",
    "status": "Not Started",
    "priority": "High",
    "due_date": "2025-12-15",
    "project_id": "proj-123",
    "tags": ["planning", "urgent"],
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T10:30:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "data": null,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Validation failed",
    "details": [
      {
        "field": "title",
        "message": "Title is required"
      },
      {
        "field": "due_date",
        "message": "Due date must be in the future"
      }
    ]
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Error Response (404 Not Found - Project doesn't exist):**
```json
{
  "data": null,
  "error": {
    "code": "PROJECT_NOT_FOUND",
    "message": "Project not found",
    "details": [
      {
        "field": "project_id",
        "message": "Project does not exist"
      }
    ]
  },
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 2.2 List Tasks

**Endpoint:** `GET /tasks`

**Purpose:** Retrieve list of user's tasks with optional filtering

**Authentication:** Required (JWT token)

**Query Parameters:**
```
?status=In Progress
&priority=High
&project_id=proj-123
&sort=due_date
&limit=50
&offset=0
```

**Query Parameter Details:**
- `status`: Filter by status (e.g., "In Progress", "Done")
- `priority`: Filter by priority (e.g., "High", "Critical")
- `project_id`: Filter by project
- `sort`: Sort field ("due_date", "created_at", "priority", "-created_at" for desc)
- `limit`: Number of results (default: 50, max: 100)
- `offset`: Pagination offset (default: 0)

**Success Response (200 OK):**
```json
{
  "data": {
    "items": [
      {
        "id": "task-123",
        "title": "Complete Q4 Planning",
        "status": "In Progress",
        "priority": "High",
        "due_date": "2025-12-15",
        "project_id": "proj-123",
        "tags": ["planning"],
        "created_at": "2025-11-16T10:30:00Z",
        "updated_at": "2025-11-16T11:00:00Z"
      },
      {
        "id": "task-456",
        "title": "Review team performance",
        "status": "Not Started",
        "priority": "Medium",
        "due_date": "2025-11-20",
        "project_id": null,
        "tags": [],
        "created_at": "2025-11-16T09:00:00Z",
        "updated_at": "2025-11-16T09:00:00Z"
      }
    ],
    "pagination": {
      "total": 25,
      "limit": 50,
      "offset": 0,
      "has_more": false
    }
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 2.3 Get Task Detail

**Endpoint:** `GET /tasks/{task_id}`

**Purpose:** Retrieve complete information for a specific task

**Authentication:** Required (JWT token)

**URL Parameters:**
- `task_id`: UUID of the task

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "task-123",
    "title": "Complete Q4 Planning",
    "description": "Prepare quarterly planning document and schedule meetings",
    "status": "In Progress",
    "priority": "High",
    "due_date": "2025-12-15",
    "project_id": "proj-123",
    "tags": ["planning", "urgent"],
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T11:00:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

**Error Response (404 Not Found):**
```json
{
  "data": null,
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "Task not found",
    "details": []
  },
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

### 2.4 Update Task

**Endpoint:** `PATCH /tasks/{task_id}`

**Purpose:** Update task information (partial update)

**Authentication:** Required (JWT token)

**Request Body:** (all fields optional)
```json
{
  "title": "Q4 Planning - Updated",
  "description": "Updated description",
  "status": "In Progress",
  "priority": "Critical",
  "due_date": "2025-12-10",
  "project_id": "proj-456",
  "tags": ["planning", "revised"]
}
```

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "task-123",
    "title": "Q4 Planning - Updated",
    "description": "Updated description",
    "status": "In Progress",
    "priority": "Critical",
    "due_date": "2025-12-10",
    "project_id": "proj-456",
    "tags": ["planning", "revised"],
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T12:00:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T12:00:00Z"
}
```

---

### 2.5 Delete Task

**Endpoint:** `DELETE /tasks/{task_id}`

**Purpose:** Delete a task (soft delete)

**Authentication:** Required (JWT token)

**Request Body:** None

**Success Response (204 No Content):**
```
No body
```

**Error Response (404 Not Found):**
```json
{
  "data": null,
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "Task not found",
    "details": []
  },
  "timestamp": "2025-11-16T12:00:00Z"
}
```

---

### 2.6 Get Task History

**Endpoint:** `GET /tasks/{task_id}/history`

**Purpose:** Retrieve complete audit trail of task changes

**Authentication:** Required (JWT token)

**Query Parameters:**
```
?field=status
&sort=desc
&limit=50
```

- `field`: Filter by specific field (e.g., "status")
- `sort`: Sort order ("asc" for oldest first, "desc" for newest first, default: "desc")
- `limit`: Number of results (default: 50, max: 200)

**Success Response (200 OK):**
```json
{
  "data": {
    "items": [
      {
        "id": "hist-789",
        "task_id": "task-123",
        "field_name": "status",
        "old_value": "Not Started",
        "new_value": "In Progress",
        "change_type": "updated",
        "timestamp": "2025-11-16T11:00:00Z",
        "changed_by": "user-123"
      },
      {
        "id": "hist-456",
        "task_id": "task-123",
        "field_name": "priority",
        "old_value": "Medium",
        "new_value": "High",
        "change_type": "updated",
        "timestamp": "2025-11-16T10:45:00Z",
        "changed_by": "user-123"
      },
      {
        "id": "hist-123",
        "task_id": "task-123",
        "field_name": "title",
        "old_value": null,
        "new_value": "Complete Q4 Planning",
        "change_type": "created",
        "timestamp": "2025-11-16T10:30:00Z",
        "changed_by": "user-123"
      }
    ],
    "pagination": {
      "total": 3,
      "limit": 50,
      "offset": 0,
      "has_more": false
    }
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

### 2.7 Get Task Status Distribution

**Endpoint:** `GET /tasks/stats/status`

**Purpose:** Get count of tasks by status for progress tracking

**Authentication:** Required (JWT token)

**Query Parameters:** (optional)
```
?project_id=proj-123
```

**Success Response (200 OK):**
```json
{
  "data": {
    "Not Started": 5,
    "In Progress": 3,
    "Blocked": 1,
    "Done": 12,
    "total": 21
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

### 2.8 Get Progress Metrics

**Endpoint:** `GET /tasks/stats/progress`

**Purpose:** Get overall progress metrics and percentages

**Authentication:** Required (JWT token)

**Query Parameters:** (optional)
```
?project_id=proj-123
```

**Success Response (200 OK):**
```json
{
  "data": {
    "total_tasks": 21,
    "completed_tasks": 12,
    "in_progress_tasks": 3,
    "not_started_tasks": 5,
    "blocked_tasks": 1,
    "completion_percentage": 57.1,
    "in_progress_percentage": 14.3
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

## 3. Project Service API

**Base URL:** `{service-url}/api/v1`

**Port:** 8003

### 3.1 Create Project

**Endpoint:** `POST /projects`

**Purpose:** Create a new project/category

**Authentication:** Required (JWT token)

**Request Body:**
```json
{
  "name": "Q4 Goals",
  "description": "Q4 2025 objectives and initiatives"
}
```

**Request Validation:**
- `name`: Required, min 1, max 100 characters
- `description`: Optional, max 1000 characters

**Success Response (201 Created):**
```json
{
  "data": {
    "id": "proj-123",
    "name": "Q4 Goals",
    "description": "Q4 2025 objectives and initiatives",
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T10:30:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 3.2 List Projects

**Endpoint:** `GET /projects`

**Purpose:** Retrieve all user's projects

**Authentication:** Required (JWT token)

**Query Parameters:**
```
?sort=created_at
&limit=50
&offset=0
```

**Success Response (200 OK):**
```json
{
  "data": {
    "items": [
      {
        "id": "proj-123",
        "name": "Q4 Goals",
        "description": "Q4 2025 objectives",
        "task_count": 8,
        "created_at": "2025-11-16T10:30:00Z",
        "updated_at": "2025-11-16T10:30:00Z"
      },
      {
        "id": "proj-456",
        "name": "Team Development",
        "description": null,
        "task_count": 5,
        "created_at": "2025-11-15T09:00:00Z",
        "updated_at": "2025-11-15T09:00:00Z"
      }
    ],
    "pagination": {
      "total": 2,
      "limit": 50,
      "offset": 0,
      "has_more": false
    }
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 3.3 Get Project Detail

**Endpoint:** `GET /projects/{project_id}`

**Purpose:** Retrieve complete information for a specific project

**Authentication:** Required (JWT token)

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "proj-123",
    "name": "Q4 Goals",
    "description": "Q4 2025 objectives and initiatives",
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T10:30:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

### 3.4 Update Project

**Endpoint:** `PATCH /projects/{project_id}`

**Purpose:** Update project information

**Authentication:** Required (JWT token)

**Request Body:**
```json
{
  "name": "Q4 Goals - Revised",
  "description": "Updated Q4 objectives"
}
```

**Success Response (200 OK):**
```json
{
  "data": {
    "id": "proj-123",
    "name": "Q4 Goals - Revised",
    "description": "Updated Q4 objectives",
    "created_at": "2025-11-16T10:30:00Z",
    "updated_at": "2025-11-16T11:00:00Z"
  },
  "error": null,
  "timestamp": "2025-11-16T11:00:00Z"
}
```

---

### 3.5 Delete Project

**Endpoint:** `DELETE /projects/{project_id}`

**Purpose:** Delete a project (soft delete)

**Authentication:** Required (JWT token)

**Success Response (204 No Content):**
```
No body
```

---

### 3.6 Get Project Tasks

**Endpoint:** `GET /projects/{project_id}/tasks`

**Purpose:** Retrieve all tasks in a specific project

**Authentication:** Required (JWT token)

**Query Parameters:**
```
?sort=due_date
&status=In Progress
&limit=50
```

**Success Response (200 OK):**
```json
{
  "data": {
    "items": [
      {
        "id": "task-123",
        "title": "Complete Q4 Planning",
        "status": "In Progress",
        "priority": "High",
        "due_date": "2025-12-15",
        "tags": ["planning"],
        "created_at": "2025-11-16T10:30:00Z"
      }
    ],
    "pagination": {
      "total": 8,
      "limit": 50,
      "offset": 0,
      "has_more": false
    }
  },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

---

## 4. Common Error Codes

| Code | HTTP Status | Description | Example |
|------|-------------|-------------|---------|
| VALIDATION_ERROR | 400 | Input validation failed | Invalid email format |
| UNAUTHORIZED | 401 | Authentication required or invalid | Missing JWT token |
| FORBIDDEN | 403 | Permission denied | Accessing another user's task |
| NOT_FOUND | 404 | Resource doesn't exist | Task doesn't exist |
| CONFLICT | 409 | Resource already exists | Email already registered |
| INVALID_TOKEN | 401 | Token is invalid or expired | Token signature invalid |
| INVALID_CREDENTIALS | 401 | Wrong email/password | Login failed |
| EMAIL_ALREADY_EXISTS | 409 | Email is already registered | Registration duplicate |
| PROJECT_NOT_FOUND | 404 | Project doesn't exist | Project referenced in task |
| TASK_NOT_FOUND | 404 | Task doesn't exist | Task detail request |
| INTERNAL_ERROR | 500 | Server error | Unexpected exception |
| SERVICE_UNAVAILABLE | 503 | Service temporarily down | Database connection failed |

---

## 5. Rate Limiting (Future)

**Note:** Rate limiting is deferred for MVP but can be added via API Gateway.

**Proposed Rate Limits:**
- 100 requests per minute per user (authentication endpoints)
- 1000 requests per minute per user (API endpoints)
- 10000 requests per minute per IP (all endpoints)

---

## 6. API Documentation

**OpenAPI/Swagger:**
- Available at `{service-url}/docs`
- Automatically generated from FastAPI code
- Includes request/response schemas and examples
- Try-it-out functionality

**Examples:**
```
Task Service Swagger: http://localhost:8001/docs
User Service Swagger: http://localhost:8002/docs
Project Service Swagger: http://localhost:8003/docs
```

---

## 7. Pagination

**Pagination Format:**
- `limit`: Number of items per page (default: 50, max: 100)
- `offset`: Pagination offset (default: 0)
- `has_more`: Boolean indicating if more items exist

**Pagination Calculation:**
```
next_offset = current_offset + limit
has_more = (total - offset - limit) > 0
```

**Example Query:**
```
GET /tasks?limit=50&offset=0  # First page
GET /tasks?limit=50&offset=50 # Second page
```

---

## 8. Filtering and Sorting

**Filter Query Parameters:**
```
?status=In Progress
&priority=High
&project_id=proj-123
```

**Sort Query Parameters:**
```
?sort=due_date        # Ascending
?sort=-created_at     # Descending (prefix with -)
```

**Sort Supported Fields:**
- Tasks: `due_date`, `created_at`, `priority`, `status`
- Projects: `created_at`, `name`

---

## References

**Related Documents:**
- `architecture.md` - System architecture
- `database-schema.md` - Database schema
- `epics.md` - Feature requirements

**API Standards:**
- RESTful API Guidelines: https://restfulapi.net/
- JSON API: https://jsonapi.org/
- OpenAPI Specification: https://spec.openapis.org/

---

_This API specification defines all endpoints and interaction patterns for the ToDo system._

_APIs should be tested with tools like Postman or cURL before deployment._
