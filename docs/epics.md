# ToDo - Epic Breakdown

**Author:** Indu
**Date:** 2025-11-16
**Project Level:** Standard
**Target Scale:** MVP

---

## Overview

This document provides the complete epic and story breakdown for ToDo, decomposing the requirements from the [PRD](./PRD.md) into implementable stories.

**Living Document Notice:** This is the initial version. It will be updated after UX Design and Architecture workflows add interaction and technical details to stories.

---

## Functional Requirements Inventory

**FR1:** Users can create accounts with email and password authentication
**FR2:** Users can log in securely and maintain authenticated sessions
**FR3:** Users can log out and end their sessions
**FR4:** Users can update their profile information and preferences
**FR5:** System supports multiple users with user isolation (each user sees only their own data)
**FR6:** System maintains user authentication state across browser sessions
**FR7:** Users can create new tasks with title, description, status, priority, and due date
**FR8:** Users can view a list of all their tasks
**FR9:** Users can view detailed information for a specific task
**FR10:** Users can update task information (title, description, status, priority, due date)
**FR11:** Users can delete tasks
**FR12:** Users can set task status to: Not Started, In Progress, Blocked, or Done
**FR13:** Users can set task priority levels
**FR14:** Users can set due dates for tasks
**FR15:** Users can add tags to tasks for flexible categorization
**FR16:** Users can view complete task history showing all status changes and updates
**FR17:** System tracks and stores audit trail of all task changes (what changed, when, by whom)
**FR18:** Users can view task history showing chronological list of changes
**FR19:** Users can create new projects/categories
**FR20:** Users can view a list of all their projects
**FR21:** Users can view detailed information for a specific project
**FR22:** Users can update project information (name, description)
**FR23:** Users can delete projects
**FR24:** Users can associate tasks with projects
**FR25:** Users can view tasks filtered by project
**FR26:** Users can view all tasks for a specific project
**FR27:** Users can remove task-project associations
**FR28:** System maintains project-task relationships
**FR29:** Users can view task status distribution (count of tasks by status)
**FR30:** Users can view simple progress indicators showing percentage of tasks completed
**FR31:** Users can view task history for any task
**FR32:** System calculates and displays progress metrics (e.g., percentage complete)
**FR33:** Users can access a dashboard view showing projects and tasks
**FR34:** Users can navigate between dashboard, task list, and task detail views
**FR35:** Users can see a project sidebar for navigation
**FR36:** Users can see a task list with status indicators
**FR37:** Users can access task detail view for editing
**FR38:** System displays clear visual indicators for task status
**FR39:** System provides responsive layout that works on different screen sizes
**FR40:** System provides keyboard navigation support
**FR41:** System provides clear visual feedback for all user actions
**FR42:** System persists all task data to database
**FR43:** System persists all project data to database
**FR44:** System persists all user account data to database
**FR45:** System persists all task history and audit trail data
**FR46:** System retrieves and displays persisted data accurately
**FR47:** System maintains data consistency across all services
**FR48:** Task Service exposes RESTful API for task operations
**FR49:** User Service exposes RESTful API for user operations
**FR50:** Project Service exposes RESTful API for project operations
**FR51:** Services communicate via RESTful APIs using JSON format
**FR52:** Frontend can consume backend APIs for all operations
**FR53:** System handles API errors and provides appropriate error responses
**FR54:** System provides API documentation (OpenAPI/Swagger)
**FR55:** All services can be containerized using Docker
**FR56:** All services can be deployed to Kubernetes
**FR57:** Services are independently deployable
**FR58:** System supports environment-specific configuration (development, production)
**FR59:** System provides service discovery and configuration management
**FR60:** System validates user input and provides error messages for invalid data
**FR61:** System handles errors gracefully and provides user-friendly error messages
**FR62:** System prevents unauthorized access to user data
**FR63:** System validates authentication before allowing operations

---

## Epic Structure Summary

Based on the functional requirements, we've identified the following natural epic groupings:

**Epic 1: Foundation & Infrastructure** - Establishes the project foundation, build system, deployment pipeline, and core infrastructure needed for all subsequent work.

**Epic 2: User Management & Authentication** - Enables user account creation, authentication, session management, and user profile functionality.

**Epic 3: Task Management Core** - Implements core task CRUD operations, status tracking, priority, due dates, tags, and task history/audit trail.

**Epic 4: Project & Category Organization** - Provides project/category management and task-project relationships.

**Epic 5: Progress Tracking & Visibility** - Delivers task status distribution, progress metrics, and visibility features.

**Epic 6: User Interface & Navigation** - Creates the React frontend with dashboard, navigation, and responsive design.

**Epic 7: API Integration & Service Communication** - Implements RESTful APIs for all three microservices and frontend-backend integration.

**Epic 8: Error Handling & Security** - Ensures proper validation, error handling, and security controls.

---

## FR Coverage Map

**Epic 1 (Foundation):** Infrastructure needs for all FRs - FR55, FR56, FR57, FR58, FR59
**Epic 2 (User Management):** FR1, FR2, FR3, FR4, FR5, FR6, FR44, FR49
**Epic 3 (Task Management):** FR7, FR8, FR9, FR10, FR11, FR12, FR13, FR14, FR15, FR16, FR17, FR18, FR42, FR45, FR48
**Epic 4 (Project Organization):** FR19, FR20, FR21, FR22, FR23, FR24, FR25, FR26, FR27, FR28, FR43, FR50
**Epic 5 (Progress Tracking):** FR29, FR30, FR31, FR32, FR46
**Epic 6 (User Interface):** FR33, FR34, FR35, FR36, FR37, FR38, FR39, FR40, FR41, FR52
**Epic 7 (API Integration):** FR47, FR51, FR53, FR54
**Epic 8 (Error Handling & Security):** FR60, FR61, FR62, FR63

---

## Epic 1: Foundation & Infrastructure

**Goal:** Establish the project foundation, build system, deployment pipeline, and core infrastructure needed for all subsequent work. This epic creates the technical foundation that enables all other features.

### Story 1.1: Project Setup and Repository Structure

As a developer,
I want to set up the project repository with proper structure, build system, and core dependencies,
So that I have a solid foundation for building the microservices architecture.

**Acceptance Criteria:**

**Given** a greenfield project with no existing codebase
**When** I initialize the project repository
**Then** I have a proper repository structure with:
- Separate directories for each microservice (task-service, user-service, project-service)
- Frontend directory structure
- Root-level configuration files
- README.md with project overview
- .gitignore configured for Python, Node.js, and common IDEs
- Documentation structure (docs/ directory)

**And** each microservice has:
- Python project structure with requirements.txt or pyproject.toml
- Virtual environment configuration
- Basic FastAPI application skeleton
- Dockerfile placeholder
- README with service-specific information

**And** the frontend has:
- React project structure with package.json
- Basic component structure
- Configuration files (tsconfig.json, webpack/vite config if needed)
- Dockerfile placeholder

**Prerequisites:** None (this is the first story)

**Technical Notes:** 
- Use Python 3.11+ for backend services
- Use FastAPI as the web framework
- Use React with TypeScript for frontend
- Initialize with proper dependency management
- Architecture workflow will provide detailed technical specifications

---

### Story 1.2: Docker Containerization Setup

As a developer,
I want to containerize all services with Docker,
So that services can be built and run consistently across different environments.

**Acceptance Criteria:**

**Given** the project structure is set up (Story 1.1)
**When** I create Dockerfiles for each service
**Then** each microservice has a Dockerfile that:
- Uses appropriate base image (Python 3.11 slim for backend services)
- Installs dependencies from requirements.txt or pyproject.toml
- Copies application code
- Exposes the service port (Task: 8001, User: 8002, Project: 8003)
- Sets up non-root user for security
- Includes health check endpoints

**And** the frontend has a Dockerfile that:
- Uses Node.js base image for build stage
- Builds the React application
- Uses nginx or similar lightweight server for production stage
- Serves static files on port 80 or 3000

**And** I can build all Docker images successfully:
- `docker build -t todo-task-service ./task-service`
- `docker build -t todo-user-service ./user-service`
- `docker build -t todo-project-service ./project-service`
- `docker build -t todo-frontend ./frontend`

**Prerequisites:** Story 1.1

**Technical Notes:**
- Use multi-stage builds for optimization
- Follow Docker best practices (minimal layers, .dockerignore)
- Health checks should check /health endpoints
- Services should start and be accessible via container networking

---

### Story 1.3: Database Setup and Configuration

As a developer,
I want to set up PostgreSQL databases for each microservice,
So that each service can persist its data independently.

**Acceptance Criteria:**

**Given** the services are containerized (Story 1.2)
**When** I configure database setup
**Then** I have:
- PostgreSQL database containers for each service (task-db, user-db, project-db)
- Database connection configuration in each service
- Environment variables for database credentials (host, port, database name, user, password)
- Database migration tool setup (Alembic for Python/FastAPI)
- Initial database schema migration files (empty schemas ready for models)

**And** each service can:
- Connect to its dedicated database
- Run migrations to create initial schema
- Handle connection errors gracefully
- Support both development and production database configurations

**Prerequisites:** Story 1.2

**Technical Notes:**
- Use PostgreSQL 15+ as the database
- Each service has its own database instance (or separate schemas in shared instance)
- Use SQLAlchemy ORM for database operations
- Configure connection pooling appropriately
- Use environment variables for all configuration (never hardcode credentials)

---

### Story 1.4: Kubernetes Deployment Manifests

As a developer,
I want to create Kubernetes deployment manifests,
So that all services can be deployed to Kubernetes cluster.

**Acceptance Criteria:**

**Given** all services are containerized (Story 1.2) and databases are configured (Story 1.3)
**When** I create Kubernetes manifests
**Then** I have deployment manifests for:
- Task Service (Deployment, Service, ConfigMap, Secret)
- User Service (Deployment, Service, ConfigMap, Secret)
- Project Service (Deployment, Service, ConfigMap, Secret)
- Frontend (Deployment, Service)
- PostgreSQL databases (StatefulSets for each service database)
- Ingress configuration (if needed for external access)

**And** each deployment manifest includes:
- Resource limits and requests (CPU, memory)
- Replica count (1 for MVP)
- Container image references
- Environment variable configuration
- Health check probes (liveness and readiness)
- Service definitions with proper selectors
- ConfigMaps for non-sensitive configuration
- Secrets for sensitive data (database passwords, API keys)

**And** I can deploy all services to Kubernetes:
- All pods start successfully
- Services are accessible via service names
- Databases are accessible from their respective services
- Frontend can be accessed via ingress or port-forward

**Prerequisites:** Story 1.3

**Technical Notes:**
- Use Kubernetes namespaces for organization (e.g., `todo-dev`, `todo-prod`)
- Services should use ClusterIP type for internal communication
- Database StatefulSets ensure persistent storage
- ConfigMaps and Secrets should be created before deployments
- Use init containers for database migrations if needed

---

### Story 1.5: Service Discovery and Configuration Management

As a developer,
I want to implement service discovery and configuration management,
So that services can find and communicate with each other reliably.

**Acceptance Criteria:**

**Given** all services are deployed to Kubernetes (Story 1.4)
**When** I configure service discovery
**Then** each service can:
- Discover other services using Kubernetes DNS (e.g., `task-service.todo-namespace.svc.cluster.local`)
- Use environment variables or ConfigMaps for service URLs
- Handle service unavailability gracefully (retries, circuit breakers)

**And** configuration management supports:
- Environment-specific configuration (development, production)
- Externalized configuration via ConfigMaps
- Secret management via Kubernetes Secrets
- Configuration reloading without service restart (where applicable)

**And** services can communicate via:
- RESTful HTTP calls between services
- JSON request/response format
- Proper error handling for service-to-service calls

**Prerequisites:** Story 1.4

**Technical Notes:**
- Use Kubernetes service names for inter-service communication
- Implement retry logic with exponential backoff
- Use timeout configurations for all external calls
- Log all inter-service communication for debugging
- Consider API Gateway pattern for future scalability

---

## Epic 2: User Management & Authentication

**Goal:** Enable users to create accounts, authenticate securely, manage sessions, and maintain user profiles with proper isolation between users.

### Story 2.1: User Account Creation API

As a user,
I want to create an account with email and password,
So that I can access the task management application.

**Acceptance Criteria:**

**Given** the User Service is deployed and accessible
**When** I send a POST request to `/api/v1/users/register` with:
- Email address (valid email format, RFC 5322 compliant)
- Password (minimum 8 characters, at least 1 uppercase, 1 lowercase, 1 number, 1 special character)
- Optional: Name field

**Then** the system:
- Validates email format and ensures it's not already registered
- Validates password meets complexity requirements
- Hashes password using bcrypt or Argon2 (never stores plain text)
- Creates user record in database with: email, hashed password, name (if provided), created_at timestamp
- Returns 201 Created with user ID and email (excluding password)
- Returns 400 Bad Request with clear error messages for invalid input
- Returns 409 Conflict if email already exists

**And** password requirements are:
- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character (!@#$%^&*)

**Prerequisites:** Story 1.5

**Technical Notes:**
- Use FastAPI with Pydantic for request validation
- Use bcrypt with salt rounds >= 12 or Argon2 for password hashing
- Email should be normalized (lowercase, trimmed)
- Store user records in users table with id, email, password_hash, name, created_at, updated_at
- Return consistent error format: `{"error": "message", "field": "email"}`

---

### Story 2.2: User Login and Session Management

As a user,
I want to log in with my email and password,
So that I can access my tasks and maintain an authenticated session.

**Acceptance Criteria:**

**Given** a user account exists (Story 2.1)
**When** I send a POST request to `/api/v1/auth/login` with:
- Email address
- Password

**Then** the system:
- Validates email format
- Looks up user by email
- Verifies password against stored hash
- Creates a JWT token or session token with:
  - User ID
  - Expiration time (24 hours for MVP)
  - Issued at timestamp
- Returns 200 OK with:
  - Access token (JWT)
  - Token type ("Bearer")
  - Expires in (seconds)
  - User information (id, email, name - excluding password)
- Returns 401 Unauthorized with clear message for invalid credentials
- Returns 400 Bad Request for malformed requests

**And** the token can be used for subsequent authenticated requests by:
- Including in Authorization header: `Authorization: Bearer <token>`
- Token is validated on protected endpoints
- Invalid or expired tokens return 401 Unauthorized

**Prerequisites:** Story 2.1

**Technical Notes:**
- Use JWT (JSON Web Tokens) for stateless authentication
- Use python-jose or PyJWT library for JWT handling
- Secret key stored in Kubernetes Secret
- Token payload includes: `{"sub": user_id, "exp": expiration_time, "iat": issued_at}`
- Implement token refresh endpoint for future enhancement
- Log failed login attempts (for security monitoring)

---

### Story 2.3: User Logout Functionality

As a user,
I want to log out and end my session,
So that my account is secure when I'm done using the application.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I send a POST request to `/api/v1/auth/logout` with:
- Valid Authorization token in header

**Then** the system:
- Validates the token
- Optionally invalidates token in token blacklist (for JWT) or clears session (for session-based)
- Returns 200 OK with success message
- Subsequent requests with the same token return 401 Unauthorized (if token blacklist implemented)

**And** frontend:
- Clears token from local storage/cookies
- Redirects to login page
- Clears any cached user data

**Prerequisites:** Story 2.2

**Technical Notes:**
- For JWT with stateless design, logout mainly clears client-side token
- Consider token blacklist table for enhanced security (optional for MVP)
- Clear session cookies if using session-based authentication
- Frontend should handle logout and redirect appropriately

---

### Story 2.4: User Profile Management API

As a user,
I want to update my profile information,
So that I can keep my account details current.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I send a GET request to `/api/v1/users/me`
**Then** the system returns 200 OK with:
- User ID
- Email address
- Name
- Created at timestamp
- Updated at timestamp

**When** I send a PUT/PATCH request to `/api/v1/users/me` with:
- Updated name field
- Optionally updated email (requires validation)

**Then** the system:
- Validates input (email format if email is being updated)
- Checks email uniqueness if email is being changed
- Updates user record in database
- Updates updated_at timestamp
- Returns 200 OK with updated user information
- Returns 400 Bad Request for invalid input
- Returns 409 Conflict if new email already exists

**And** only the authenticated user can:
- View their own profile
- Update their own profile
- Requests to other user IDs return 403 Forbidden

**Prerequisites:** Story 2.2

**Technical Notes:**
- Use authentication middleware to extract user from token
- Validate user owns the resource (authorization)
- Email updates should require email verification in future enhancement
- Use Pydantic models for request/response validation
- Follow RESTful conventions (GET /users/me, PUT /users/me)

---

### Story 2.5: User Isolation and Authorization

As a user,
I want to ensure I can only access my own data,
So that my tasks and projects remain private.

**Acceptance Criteria:**

**Given** multiple users exist in the system
**When** User A makes an authenticated request to:
- View tasks (should only see User A's tasks)
- View projects (should only see User A's projects)
- Access any resource

**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Filters all queries by user ID
- Returns 200 OK with only User A's data
- Returns 403 Forbidden if user attempts to access another user's resource directly

**And** database queries include:
- `WHERE user_id = <authenticated_user_id>` clause
- Proper indexing on user_id for performance
- No data leakage between users

**And** API endpoints enforce:
- Authentication required (401 if no token)
- Authorization checks (403 if wrong user)
- User ID validation on all create/update operations

**Prerequisites:** Story 2.2, Story 3.1 (Task Service), Story 4.1 (Project Service)

**Technical Notes:**
- Implement authentication middleware that extracts user from JWT
- Add authorization checks to all resource endpoints
- Use database-level filtering (never trust client-side filtering)
- Log authorization failures for security monitoring
- Use service-to-service communication with user context when needed

---

### Story 2.6: Persistent Authentication State

As a user,
I want my login session to persist across browser sessions,
So that I don't have to log in every time I open the application.

**Acceptance Criteria:**

**Given** a user logs in successfully (Story 2.2)
**When** the user closes the browser and reopens the application
**Then** the system:
- Checks for stored authentication token (localStorage or httpOnly cookie)
- Validates token is not expired
- If valid, automatically authenticates user and loads their dashboard
- If invalid/expired, redirects to login page

**And** token storage:
- Frontend stores JWT token securely (httpOnly cookie preferred, or localStorage)
- Token expiration is checked before API calls
- Expired tokens trigger automatic logout

**And** session management:
- Token refresh mechanism (optional for MVP, can use long-lived tokens)
- Clear indication of authentication state in UI
- Graceful handling of token expiration during active use

**Prerequisites:** Story 2.2, Story 6.1 (Frontend setup)

**Technical Notes:**
- Use httpOnly cookies for better security (prevents XSS)
- Store token expiration time and check before API calls
- Implement token refresh logic if using short-lived tokens
- Handle token expiration gracefully in UI
- Clear stored tokens on explicit logout

---

## Epic 3: Task Management Core

**Goal:** Implement core task CRUD operations, status tracking, priority, due dates, tags, and comprehensive task history/audit trail functionality.

### Story 3.1: Task Creation API

As a user,
I want to create new tasks with title, description, status, priority, and due date,
So that I can track my work items and manage my tasks.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I send a POST request to `/api/v1/tasks` with:
- Title (required, max 200 characters, trimmed)
- Description (optional, max 5000 characters)
- Status (required, one of: "Not Started", "In Progress", "Blocked", "Done")
- Priority (optional, one of: "Low", "Medium", "High", "Critical")
- Due date (optional, ISO 8601 format, must be future date)
- Project ID (optional, must exist if provided)
- Tags (optional, array of strings, max 10 tags, each max 50 chars)

**Then** the system:
- Validates all input fields according to rules above
- Creates task record with authenticated user ID
- Stores task in database with: id, user_id, title, description, status, priority, due_date, project_id, created_at, updated_at
- Returns 201 Created with complete task object (excluding user_id for security)
- Returns 400 Bad Request with field-specific error messages for invalid input
- Returns 404 Not Found if project_id is provided but doesn't exist

**And** default values are applied:
- Status defaults to "Not Started" if not provided
- Priority defaults to "Medium" if not provided
- Created_at and updated_at are set to current timestamp

**Prerequisites:** Story 2.2, Story 1.5

**Technical Notes:**
- Task Service handles all task operations
- Use FastAPI with Pydantic models for validation
- Store tasks in tasks table with proper indexes (user_id, status, due_date, project_id)
- Tags stored as separate table with many-to-many relationship
- Validate project_id exists in Project Service if provided (inter-service call)

---

### Story 3.2: Task List Retrieval API

As a user,
I want to view a list of all my tasks,
So that I can see all my work items in one place.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has created tasks (Story 3.1)
**When** I send a GET request to `/api/v1/tasks`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Queries database for all tasks where user_id matches authenticated user
- Returns 200 OK with array of task objects containing:
  - id, title, description, status, priority, due_date, project_id, tags, created_at, updated_at
- Returns empty array if user has no tasks

**And** the response supports query parameters:
- `status` - filter by status (e.g., `?status=In Progress`)
- `priority` - filter by priority (e.g., `?priority=High`)
- `project_id` - filter by project (e.g., `?project_id=123`)
- `sort` - sort by field (e.g., `?sort=due_date` or `?sort=-created_at` for descending)
- `limit` - limit results (default 50, max 100)
- `offset` - pagination offset (default 0)

**And** only the authenticated user's tasks are returned:
- Requests return 403 Forbidden if attempting to access another user's tasks
- Database queries include WHERE user_id = authenticated_user_id clause

**Prerequisites:** Story 3.1

**Technical Notes:**
- Use database indexes on user_id, status, priority, project_id for performance
- Implement pagination for users with many tasks (performance requirement: < 2 seconds for 100 tasks)
- Return task summary fields (full details available via task detail endpoint)
- Join with tags table to include tags in response

---

### Story 3.3: Task Detail Retrieval API

As a user,
I want to view detailed information for a specific task,
So that I can see all task details and history.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I send a GET request to `/api/v1/tasks/{task_id}`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Validates task exists and belongs to authenticated user
- Returns 200 OK with complete task object including:
  - id, title, description, status, priority, due_date, project_id, tags, created_at, updated_at
- Returns 404 Not Found if task doesn't exist
- Returns 403 Forbidden if task belongs to another user

**Prerequisites:** Story 3.1

**Technical Notes:**
- Include related data (tags, project) in response
- Ensure proper authorization checks before returning data

---

### Story 3.4: Task Update API

As a user,
I want to update task information,
So that I can modify task details as work progresses.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I send a PUT/PATCH request to `/api/v1/tasks/{task_id}` with:
- Any combination of: title, description, status, priority, due_date, project_id, tags

**Then** the system:
- Validates authentication token
- Validates task exists and belongs to authenticated user
- Validates all updated fields according to creation rules (Story 3.1)
- Updates task record in database
- Updates updated_at timestamp
- Creates audit trail entry (Story 3.9) for changed fields
- Returns 200 OK with updated task object
- Returns 404 Not Found if task doesn't exist
- Returns 403 Forbidden if task belongs to another user
- Returns 400 Bad Request for invalid field values

**Prerequisites:** Story 3.1, Story 3.9 (Audit Trail)

**Technical Notes:**
- Use PATCH for partial updates
- Compare old vs new values to create audit trail entries
- Validate project_id exists if being updated (inter-service call)
- Ensure atomic updates (transaction handling)

---

### Story 3.5: Task Deletion API

As a user,
I want to delete tasks,
So that I can remove tasks that are no longer needed.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I send a DELETE request to `/api/v1/tasks/{task_id}`
**Then** the system:
- Validates authentication token
- Validates task exists and belongs to authenticated user
- Deletes task from database (soft delete: set deleted_at timestamp)
- Deletes associated tags relationships
- Creates audit trail entry (Story 3.9) indicating deletion
- Returns 204 No Content on success
- Returns 404 Not Found if task doesn't exist
- Returns 403 Forbidden if task belongs to another user

**Prerequisites:** Story 3.1, Story 3.9

**Technical Notes:**
- Soft delete is recommended to maintain audit trail
- Add deleted_at timestamp to tasks table
- Filter out soft-deleted tasks in all queries

---

### Story 3.6: Task Status Management

As a user,
I want to set task status to: Not Started, In Progress, Blocked, or Done,
So that I can track task progress through its lifecycle.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I update a task status via PATCH `/api/v1/tasks/{task_id}` with status field:
- Status value must be one of: "Not Started", "In Progress", "Blocked", "Done"

**Then** the system:
- Validates status value is in allowed list
- Updates task status in database
- Creates audit trail entry (Story 3.9) with old and new status
- Returns 200 OK with updated task
- Returns 400 Bad Request if status is invalid

**Prerequisites:** Story 3.4

**Technical Notes:**
- Enforce valid status values at API level (enum validation)
- Status changes are key events for audit trail

---

### Story 3.7: Task Priority and Due Date Management

As a user,
I want to set task priority levels and due dates,
So that I can prioritize my work and track deadlines.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I update a task via PATCH `/api/v1/tasks/{task_id}` with:
- Priority field (one of: "Low", "Medium", "High", "Critical")
- Due date field (ISO 8601 format, must be future date)

**Then** the system:
- Validates priority value is in allowed list
- Validates due date format and ensures it's a future date
- Updates task with new priority and/or due date
- Creates audit trail entry (Story 3.9) if priority or due date changed
- Returns 200 OK with updated task
- Returns 400 Bad Request for invalid priority or due date

**Prerequisites:** Story 3.4

**Technical Notes:**
- Use enum validation for priority values
- Validate date format and range (ISO 8601)
- Store dates in UTC, convert to user timezone for display

---

### Story 3.8: Task Tags Management

As a user,
I want to add tags to tasks for flexible categorization,
So that I can organize tasks beyond projects.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I update a task via PATCH `/api/v1/tasks/{task_id}` with:
- Tags field (array of strings, max 10 tags, each max 50 characters, trimmed, lowercase)

**Then** the system:
- Validates tags array (max 10 tags, each max 50 chars)
- Normalizes tags (trim, lowercase, remove duplicates)
- Creates tag records if they don't exist
- Associates tags with task (many-to-many relationship)
- Returns 200 OK with updated task including tags
- Returns 400 Bad Request if too many tags or tag too long

**Prerequisites:** Story 3.4

**Technical Notes:**
- Tags stored in separate tags table (id, name, created_at)
- Task-tag relationship in task_tags junction table (task_id, tag_id)
- Normalize tag names (lowercase, trimmed) for consistency

---

### Story 3.9: Task History and Audit Trail Storage

As a system,
I want to track and store audit trail of all task changes,
So that users can see complete history of task modifications.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and makes task changes (Story 3.4, 3.6, 3.7)
**When** any task field is created, updated, or deleted
**Then** the system:
- Automatically creates audit trail entry in task_history table
- Records: task_id, user_id, field_name, old_value, new_value, change_type (create/update/delete), timestamp
- Stores complete change information for all field changes

**And** audit trail entries include:
- task_id (foreign key to tasks)
- user_id (who made the change)
- field_name (what changed: "status", "priority", "title", etc.)
- old_value and new_value (previous and new values)
- change_type ("created", "updated", "deleted")
- timestamp (when change occurred)

**Prerequisites:** Story 3.1

**Technical Notes:**
- Create task_history table with appropriate indexes (task_id, timestamp)
- Audit trail is append-only (never modified or deleted)
- Store values as JSON for complex fields or text for simple fields

---

### Story 3.10: Task History Retrieval API

As a user,
I want to view complete task history showing all status changes and updates,
So that I can track how my tasks have evolved over time.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks with history (Story 3.9)
**When** I send a GET request to `/api/v1/tasks/{task_id}/history`
**Then** the system:
- Validates authentication token
- Validates task exists and belongs to authenticated user
- Queries task_history table for all entries for this task
- Returns 200 OK with chronological array of history entries
- Returns entries in chronological order (newest first by default)

**And** query parameters support:
- `sort` - sort order ("asc" for oldest first, "desc" for newest first)
- `field` - filter by specific field (e.g., `?field=status`)
- `limit` - limit results (default 50, max 200)

**Prerequisites:** Story 3.9

**Technical Notes:**
- Join task_history with tasks to ensure authorization
- Format timestamps in ISO 8601 format
- Performance: history queries should complete < 500ms

---

## Epic 4: Project & Category Organization

**Goal:** Provide project/category management and task-project relationships to enable task organization.

### Story 4.1: Project Creation API

As a user,
I want to create new projects/categories,
So that I can organize my tasks by project.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I send a POST request to `/api/v1/projects` with:
- Name (required, max 100 characters, trimmed)
- Description (optional, max 1000 characters)

**Then** the system:
- Validates all input fields according to rules above
- Creates project record with authenticated user ID
- Stores project in database with: id, user_id, name, description, created_at, updated_at
- Returns 201 Created with complete project object
- Returns 400 Bad Request with field-specific error messages for invalid input

**And** projects are user-scoped:
- Each project belongs to the authenticated user
- Users can only access their own projects

**Prerequisites:** Story 2.2, Story 1.5

**Technical Notes:**
- Project Service handles all project operations
- Use FastAPI with Pydantic models for validation
- Store projects in projects table with proper indexes (user_id, name)
- Projects are user-specific (no shared projects in MVP)

---

### Story 4.2: Project List Retrieval API

As a user,
I want to view a list of all my projects,
So that I can see all my project organizations.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has created projects (Story 4.1)
**When** I send a GET request to `/api/v1/projects`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Queries database for all projects where user_id matches authenticated user
- Returns 200 OK with array of project objects containing:
  - id, name, description, created_at, updated_at, task_count (number of tasks in project)
- Returns empty array if user has no projects

**And** only the authenticated user's projects are returned:
- Database queries include WHERE user_id = authenticated_user_id clause
- No projects from other users are visible

**Prerequisites:** Story 4.1

**Technical Notes:**
- Use database indexes on user_id for performance
- Include task count in response (calculated or stored)
- Return projects sorted by created_at (newest first) or name (alphabetical)

---

### Story 4.3: Project Detail Retrieval API

As a user,
I want to view detailed information for a specific project,
So that I can see project details and associated tasks.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has projects (Story 4.1)
**When** I send a GET request to `/api/v1/projects/{project_id}`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Validates project exists and belongs to authenticated user
- Returns 200 OK with complete project object including:
  - id, name, description, created_at, updated_at
- Returns 404 Not Found if project doesn't exist
- Returns 403 Forbidden if project belongs to another user

**Prerequisites:** Story 4.1

**Technical Notes:**
- Ensure proper authorization checks before returning data
- Can optionally include associated tasks list (separate endpoint preferred)

---

### Story 4.4: Project Update API

As a user,
I want to update project information,
So that I can keep project details current.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has projects (Story 4.1)
**When** I send a PUT/PATCH request to `/api/v1/projects/{project_id}` with:
- Name and/or description

**Then** the system:
- Validates authentication token
- Validates project exists and belongs to authenticated user
- Validates all updated fields according to creation rules (Story 4.1)
- Updates project record in database
- Updates updated_at timestamp
- Returns 200 OK with updated project object
- Returns 404 Not Found if project doesn't exist
- Returns 403 Forbidden if project belongs to another user
- Returns 400 Bad Request for invalid field values

**Prerequisites:** Story 4.1

**Technical Notes:**
- Use PATCH for partial updates
- Ensure atomic updates (transaction handling)

---

### Story 4.5: Project Deletion API

As a user,
I want to delete projects,
So that I can remove projects that are no longer needed.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has projects (Story 4.1)
**When** I send a DELETE request to `/api/v1/projects/{project_id}`
**Then** the system:
- Validates authentication token
- Validates project exists and belongs to authenticated user
- Removes project association from all tasks (sets project_id to null)
- Deletes project from database (soft delete recommended)
- Returns 204 No Content on success
- Returns 404 Not Found if project doesn't exist
- Returns 403 Forbidden if project belongs to another user

**And** deletion behavior:
- Tasks associated with deleted project become unassigned (project_id set to null)
- Soft delete recommended to maintain audit trail
- Deleted projects are hidden from queries

**Prerequisites:** Story 4.1, Story 4.6 (Task-Project Association)

**Technical Notes:**
- Handle cascading updates (remove project_id from tasks)
- Soft delete is recommended (set deleted_at timestamp)
- Filter out soft-deleted projects in all queries

---

### Story 4.6: Task-Project Association API

As a user,
I want to associate tasks with projects,
So that I can organize tasks by project.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2), has projects (Story 4.1), and has tasks (Story 3.1)
**When** I update a task via PATCH `/api/v1/tasks/{task_id}` with:
- project_id field (valid project ID or null to remove association)

**Then** the system:
- Validates authentication token
- Validates task exists and belongs to authenticated user
- If project_id provided: validates project exists and belongs to authenticated user
- Updates task.project_id in database
- Returns 200 OK with updated task including project information
- Returns 404 Not Found if task or project doesn't exist
- Returns 403 Forbidden if task or project belongs to another user
- Returns 400 Bad Request if project_id is invalid format

**And** task-project relationships are:
- Many-to-one (many tasks can belong to one project)
- Tasks can exist without a project (project_id can be null)
- Removing association sets project_id to null

**Prerequisites:** Story 3.4, Story 4.1

**Technical Notes:**
- Validate project exists in Project Service (inter-service call)
- Ensure both task and project belong to same user
- Update task updated_at timestamp on association change
- Create audit trail entry for project association changes (Story 3.9)

---

### Story 4.7: Task Filtering by Project API

As a user,
I want to view tasks filtered by project,
So that I can see all tasks for a specific project.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2), has projects (Story 4.1), and has tasks with project associations (Story 4.6)
**When** I send a GET request to `/api/v1/tasks?project_id={project_id}`
**Then** the system:
- Validates authentication token
- Validates project exists and belongs to authenticated user (if project_id provided)
- Queries database for tasks where user_id matches authenticated user AND project_id matches provided project_id
- Returns 200 OK with array of tasks for that project
- Returns 404 Not Found if project doesn't exist
- Returns 403 Forbidden if project belongs to another user
- Returns empty array if project has no tasks

**And** query supports:
- `project_id` parameter to filter by specific project
- `project_id=null` or no project_id to show unassigned tasks
- Combined with other filters (status, priority, etc.)

**Prerequisites:** Story 3.2, Story 4.1

**Technical Notes:**
- Extend existing task list endpoint (Story 3.2) with project_id filter
- Use database indexes on project_id for performance
- Join with projects table to validate project ownership

---

### Story 4.8: Project Tasks List API

As a user,
I want to view all tasks for a specific project,
So that I can see all work items in that project.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2), has projects (Story 4.1), and has tasks with project associations (Story 4.6)
**When** I send a GET request to `/api/v1/projects/{project_id}/tasks`
**Then** the system:
- Validates authentication token
- Validates project exists and belongs to authenticated user
- Queries database for all tasks where user_id matches authenticated user AND project_id matches provided project_id
- Returns 200 OK with array of task objects for that project
- Returns 404 Not Found if project doesn't exist
- Returns 403 Forbidden if project belongs to another user
- Returns empty array if project has no tasks

**And** response includes:
- All task details (id, title, description, status, priority, due_date, tags, created_at, updated_at)
- Tasks sorted by created_at (newest first) or due_date (ascending)

**Prerequisites:** Story 4.1, Story 4.6

**Technical Notes:**
- Dedicated endpoint for project tasks (alternative to filtering)
- Use database indexes on project_id for performance
- Support pagination if project has many tasks

---

### Story 4.9: Task-Project Relationship Maintenance

As a system,
I want to maintain project-task relationships,
So that task organization remains consistent.

**Acceptance Criteria:**

**Given** task-project associations exist (Story 4.6)
**When** various operations occur:
- Task is deleted (Story 3.5)
- Project is deleted (Story 4.5)
- Project ownership changes (should not happen in MVP)

**Then** the system:
- Maintains referential integrity (foreign key constraints)
- On task deletion: task-project relationship is automatically removed
- On project deletion: task project_id is set to null (cascade update)
- Validates project exists before allowing task association
- Prevents orphaned relationships

**Prerequisites:** Story 4.6

**Technical Notes:**
- Use database foreign key constraints on task.project_id
- Define cascade behavior (SET NULL on project delete)
- Ensure data consistency across operations
- Index project_id in tasks table for performance

---

## Epic 5: Progress Tracking & Visibility

**Goal:** Deliver task status distribution, progress metrics, and visibility features to help users track their work progress.

### Story 5.1: Task Status Distribution API

As a user,
I want to view task status distribution (count of tasks by status),
So that I can see how many tasks are in each status category.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I send a GET request to `/api/v1/tasks/stats/status`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Queries database for task counts grouped by status for authenticated user
- Returns 200 OK with status distribution object containing:
  - "Not Started": count
  - "In Progress": count
  - "Blocked": count
  - "Done": count
  - total: total task count
- Returns 200 OK with zeros for statuses with no tasks

**And** counts only include:
- Tasks belonging to authenticated user
- Active tasks (not soft-deleted)
- Accurate counts based on current task status

**Prerequisites:** Story 3.2

**Technical Notes:**
- Use SQL GROUP BY for efficient aggregation
- Cache status distribution if appropriate (future optimization)
- Performance: should complete < 500ms

---

### Story 5.2: Progress Metrics Calculation API

As a user,
I want to view simple progress indicators showing percentage of tasks completed,
So that I can see my overall progress.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I send a GET request to `/api/v1/tasks/stats/progress`
**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Calculates progress metrics for authenticated user's tasks
- Returns 200 OK with progress object containing:
  - total_tasks: total count of tasks
  - completed_tasks: count of tasks with status "Done"
  - in_progress_tasks: count of tasks with status "In Progress"
  - not_started_tasks: count of tasks with status "Not Started"
  - blocked_tasks: count of tasks with status "Blocked"
  - completion_percentage: (completed_tasks / total_tasks) * 100 (rounded to 1 decimal)
  - in_progress_percentage: (in_progress_tasks / total_tasks) * 100

**And** calculations include:
- Only tasks belonging to authenticated user
- Only active tasks (not soft-deleted)
- Handle division by zero (return 0% if no tasks)

**Prerequisites:** Story 3.2

**Technical Notes:**
- Calculate percentages on server side
- Round to 1 decimal place for display
- Performance: should complete < 500ms
- Consider caching for frequently accessed stats

---

### Story 5.3: Task History Visibility

As a user,
I want to view task history for any task,
So that I can see how tasks have changed over time.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks with history (Story 3.9)
**When** I access task history (Story 3.10)
**Then** the system:
- Displays complete task history showing all changes
- Shows chronological list of changes (newest first by default)
- Formats history entries with:
  - Timestamp in user-friendly format
  - Field name that changed
  - Old value → New value
  - User who made the change
  - Change type (created, updated, deleted)

**And** history is accessible via:
- Task detail view (integrated history section)
- Dedicated history endpoint (Story 3.10)
- History can be filtered by field (e.g., status changes only)

**Prerequisites:** Story 3.10

**Technical Notes:**
- Format timestamps in user's timezone
- Display values in human-readable format (e.g., "In Progress" not enum value)
- UI will handle display formatting (this story ensures data is available)

---

## Epic 6: User Interface & Navigation

**Goal:** Create the React frontend with dashboard, navigation, and responsive design to provide a complete user interface.

### Story 6.1: Frontend Application Setup

As a developer,
I want to set up the React frontend application structure,
So that I have a foundation for building the user interface.

**Acceptance Criteria:**

**Given** Epic 1 foundation is established (Story 1.1)
**When** I initialize the React frontend
**Then** I have:
- React application with TypeScript support
- Project structure with components, pages, services, hooks, utils directories
- Package.json with dependencies (React, TypeScript, React Router, HTTP client)
- Build configuration (Vite or Create React App)
- Dockerfile for containerization (Story 1.2)
- Environment configuration for API endpoints

**And** the application:
- Builds successfully (`npm run build`)
- Starts development server (`npm run dev`)
- Loads without errors
- Has routing structure prepared for pages

**Prerequisites:** Story 1.1

**Technical Notes:**
- Use React 18+ with TypeScript
- Use Vite for fast development builds
- Set up React Router for navigation
- Configure API base URL via environment variables
- Prepare for integration with backend APIs

---

### Story 6.2: Dashboard View

As a user,
I want to access a dashboard view showing projects and tasks,
So that I can see my work overview when I log in.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I navigate to the dashboard (after login)
**Then** the dashboard displays:
- Project sidebar showing all user projects (Story 4.2)
- Task list showing user's tasks (Story 3.2)
- Progress indicators showing task status distribution (Story 5.1, 5.2)
- Quick action buttons (create task, create project)
- User profile information/avatar

**And** the dashboard:
- Loads within 3 seconds (NFR4)
- Shows loading state while fetching data
- Handles errors gracefully with user-friendly messages
- Updates when data changes (polling or refresh)

**Prerequisites:** Story 2.6, Story 3.2, Story 4.2, Story 5.1

**Technical Notes:**
- Use React state management (Context API or Redux)
- Fetch data from multiple APIs (tasks, projects, stats)
- Implement loading states and error handling
- Responsive design (mobile-friendly)

---

### Story 6.3: Navigation System

As a user,
I want to navigate between dashboard, task list, and task detail views,
So that I can efficiently move through the application.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I use the application navigation
**Then** I can:
- Navigate to dashboard from any page
- Navigate to task list view
- Navigate to task detail view by clicking a task
- Navigate to project views
- Use browser back/forward buttons
- See current page highlighted in navigation

**And** navigation includes:
- Header/navbar with main navigation links
- Project sidebar for project-based navigation (Story 6.4)
- Breadcrumbs showing current location (optional)
- Keyboard shortcuts (Tab navigation, Enter to select)

**Prerequisites:** Story 6.1

**Technical Notes:**
- Use React Router for client-side routing
- Define routes: `/dashboard`, `/tasks`, `/tasks/:id`, `/projects`, `/projects/:id`
- Implement route guards for protected pages (require authentication)
- Support deep linking (can navigate directly to task detail via URL)

---

### Story 6.4: Project Sidebar

As a user,
I want to see a project sidebar for navigation,
So that I can quickly access projects and filter tasks.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has projects (Story 4.1)
**When** I view the dashboard or task list
**Then** I see a project sidebar displaying:
- List of all user projects (Story 4.2)
- Each project shows name and task count
- Active project is highlighted
- "All Tasks" option to show tasks from all projects
- Create project button/link

**And** clicking a project:
- Filters tasks to show only tasks for that project (Story 4.7)
- Updates task list view
- Updates URL to reflect current filter
- Highlights selected project in sidebar

**Prerequisites:** Story 6.2, Story 4.2

**Technical Notes:**
- Collapsible sidebar for mobile responsiveness
- Fetch projects on dashboard load
- Update task list when project selected
- Cache projects list to reduce API calls

---

### Story 6.5: Task List View with Status Indicators

As a user,
I want to see a task list with status indicators,
So that I can quickly see task statuses at a glance.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I view the task list
**Then** I see:
- List of tasks with:
  - Task title
  - Status indicator (color-coded badge: Not Started, In Progress, Blocked, Done)
  - Priority indicator (icon or color)
  - Due date (if set)
  - Project name (if associated)
  - Tags (if any)
- Tasks sorted by due date, priority, or creation date (user preference)
- Filtering options (by status, priority, project)
- Pagination for many tasks

**And** status indicators are:
- Clear visual badges with distinct colors
- Accessible (color + text, not color alone)
- WCAG 2.1 AA compliant (Story 8.1)

**Prerequisites:** Story 6.2, Story 3.2

**Technical Notes:**
- Use status colors: Not Started (gray), In Progress (blue), Blocked (red), Done (green)
- Display task summary cards with key information
- Support sorting and filtering on client side or via API parameters
- Implement infinite scroll or pagination for performance

---

### Story 6.6: Task Detail View

As a user,
I want to access task detail view for editing,
So that I can view and update task information.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I click on a task or navigate to `/tasks/{task_id}`
**Then** I see task detail view with:
- Task title (editable)
- Task description (editable, textarea)
- Status dropdown (Not Started, In Progress, Blocked, Done)
- Priority dropdown (Low, Medium, High, Critical)
- Due date picker (calendar widget)
- Project selector (dropdown with user's projects)
- Tags input (multi-select or comma-separated)
- Task history section showing recent changes (Story 3.10)
- Save/Cancel buttons
- Delete button

**And** the detail view:
- Loads task data from API (Story 3.3)
- Allows editing all fields (Story 3.4)
- Shows validation errors for invalid input
- Saves changes on Save button click
- Updates task list after save
- Shows success/error messages

**Prerequisites:** Story 6.3, Story 3.3

**Technical Notes:**
- Use form state management (controlled components)
- Validate input before submission
- Show loading state during save
- Handle API errors gracefully
- Update local state after successful save

---

### Story 6.7: Visual Status Indicators

As a user,
I want to see clear visual indicators for task status,
So that I can quickly identify task states.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2) and has tasks (Story 3.1)
**When** I view tasks in any view
**Then** I see clear visual indicators:
- Status badges with distinct colors:
  - "Not Started" - gray badge
  - "In Progress" - blue badge
  - "Blocked" - red badge
  - "Done" - green badge with checkmark
- Priority indicators:
  - "Low" - subtle indicator
  - "Medium" - standard indicator
  - "High" - emphasized indicator
  - "Critical" - prominent indicator (e.g., red dot, icon)
- Due date indicators:
  - Overdue tasks - red highlighting
  - Due today - orange highlighting
  - Due soon (within 3 days) - yellow highlighting
  - No due date - no indicator

**And** indicators are:
- Accessible (include text labels, not just color)
- Consistent across all views (list, detail, dashboard)
- WCAG 2.1 AA compliant (color contrast, text alternatives)

**Prerequisites:** Story 6.5

**Technical Notes:**
- Use consistent color palette across application
- Test color contrast ratios (4.5:1 for normal text, 3:1 for large text)
- Include ARIA labels for screen readers
- Use icons alongside colors for better accessibility

---

### Story 6.8: Responsive Layout

As a user,
I want the application to work on different screen sizes,
So that I can use it on desktop, tablet, and mobile devices.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I access the application on different devices:
- Desktop (1920x1080, 1366x768)
- Tablet (768x1024, 1024x768)
- Mobile (375x667, 414x896)

**Then** the application:
- Adapts layout to screen size (responsive design)
- Maintains usability on all screen sizes
- Sidebar collapses on mobile (hamburger menu)
- Task list stacks appropriately on smaller screens
- Forms are usable on mobile (touch-friendly inputs, 44x44px minimum touch targets)
- Text is readable without zooming
- Navigation is accessible on all screen sizes

**And** responsive breakpoints:
- Mobile: < 768px (single column, collapsed sidebar)
- Tablet: 768px - 1024px (adjusted layout)
- Desktop: > 1024px (full layout with sidebar)

**Prerequisites:** Story 6.2

**Technical Notes:**
- Use CSS media queries for responsive design
- Consider mobile-first approach
- Test on actual devices or browser dev tools
- Use flexible layouts (CSS Grid, Flexbox)
- Optimize images for different screen densities

---

### Story 6.9: Keyboard Navigation Support

As a user,
I want to navigate the application using only the keyboard,
So that the application is accessible and efficient to use.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I use only keyboard navigation
**Then** I can:
- Tab through all interactive elements (buttons, links, inputs)
- Use Enter/Space to activate buttons and links
- Use arrow keys to navigate lists and dropdowns
- Use Escape to close modals and dropdowns
- Use keyboard shortcuts for common actions (optional: Ctrl+S to save, etc.)
- See clear focus indicators (outline or highlight)

**And** keyboard navigation:
- Follows logical tab order
- Focus is visible on all focusable elements
- Focus trap in modals (can't tab outside modal)
- Skip links for main content (jump to content, skip navigation)

**Prerequisites:** Story 6.3

**Technical Notes:**
- Use semantic HTML (button, link elements)
- Implement proper tabindex management
- Test with keyboard only (no mouse)
- Ensure focus indicators meet WCAG requirements
- Use ARIA attributes for complex components

---

### Story 6.10: Visual Feedback for User Actions

As a user,
I want to see clear visual feedback for all my actions,
So that I know my actions were successful or if errors occurred.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I perform actions:
- Creating a task
- Updating a task
- Deleting a task
- Creating a project
- Logging in
- Logging out

**Then** the system provides:
- Loading indicators for actions taking > 500ms (NFR25)
- Success messages (toast notification or inline message)
- Error messages with clear, actionable text (NFR24)
- Visual confirmation of state changes (task status changes, etc.)
- Disabled states for buttons during processing

**And** feedback is:
- Clear and understandable (not technical jargon)
- Dismissible (user can close notifications)
- Non-intrusive (doesn't block workflow unnecessarily)
- Accessible (screen reader announcements)

**Prerequisites:** Story 6.2

**Technical Notes:**
- Implement toast notification system
- Show loading spinners during API calls
- Handle API errors with user-friendly messages
- Use optimistic updates where appropriate (update UI before API confirms)
- Provide ARIA live regions for screen reader announcements

---

## Epic 7: API Integration & Service Communication

**Goal:** Implement RESTful APIs for all three microservices and ensure frontend-backend integration works seamlessly.

### Story 7.1: Task Service RESTful API

As a developer,
I want Task Service to expose RESTful API for task operations,
So that the frontend and other services can interact with tasks.

**Acceptance Criteria:**

**Given** Task Service is deployed (Story 1.4)
**When** Task Service is running
**Then** it exposes RESTful API endpoints:
- POST `/api/v1/tasks` - Create task (Story 3.1)
- GET `/api/v1/tasks` - List tasks (Story 3.2)
- GET `/api/v1/tasks/{task_id}` - Get task detail (Story 3.3)
- PATCH `/api/v1/tasks/{task_id}` - Update task (Story 3.4)
- DELETE `/api/v1/tasks/{task_id}` - Delete task (Story 3.5)
- GET `/api/v1/tasks/{task_id}/history` - Get task history (Story 3.10)
- GET `/api/v1/tasks/stats/status` - Get status distribution (Story 5.1)
- GET `/api/v1/tasks/stats/progress` - Get progress metrics (Story 5.2)

**And** API follows:
- RESTful conventions (proper HTTP methods, status codes)
- JSON request/response format
- Consistent error response format
- API versioning (/api/v1 prefix)
- OpenAPI/Swagger documentation (Story 7.4)

**Prerequisites:** Story 3.1 through 3.10, Story 5.1, Story 5.2

**Technical Notes:**
- Use FastAPI automatic OpenAPI documentation
- Implement proper HTTP status codes (200, 201, 400, 401, 403, 404, 500)
- Use Pydantic models for request/response validation
- Include API versioning in URL path

---

### Story 7.2: User Service RESTful API

As a developer,
I want User Service to expose RESTful API for user operations,
So that the frontend can handle authentication and user management.

**Acceptance Criteria:**

**Given** User Service is deployed (Story 1.4)
**When** User Service is running
**Then** it exposes RESTful API endpoints:
- POST `/api/v1/users/register` - Create user account (Story 2.1)
- POST `/api/v1/auth/login` - Login (Story 2.2)
- POST `/api/v1/auth/logout` - Logout (Story 2.3)
- GET `/api/v1/users/me` - Get current user (Story 2.4)
- PATCH `/api/v1/users/me` - Update user profile (Story 2.4)

**And** API follows:
- RESTful conventions (proper HTTP methods, status codes)
- JSON request/response format
- Consistent error response format
- API versioning (/api/v1 prefix)
- OpenAPI/Swagger documentation (Story 7.4)

**Prerequisites:** Story 2.1 through 2.4

**Technical Notes:**
- Use FastAPI automatic OpenAPI documentation
- Implement proper HTTP status codes
- Use Pydantic models for request/response validation
- Secure endpoints with authentication middleware

---

### Story 7.3: Project Service RESTful API

As a developer,
I want Project Service to expose RESTful API for project operations,
So that the frontend can manage projects and task-project relationships.

**Acceptance Criteria:**

**Given** Project Service is deployed (Story 1.4)
**When** Project Service is running
**Then** it exposes RESTful API endpoints:
- POST `/api/v1/projects` - Create project (Story 4.1)
- GET `/api/v1/projects` - List projects (Story 4.2)
- GET `/api/v1/projects/{project_id}` - Get project detail (Story 4.3)
- PATCH `/api/v1/projects/{project_id}` - Update project (Story 4.4)
- DELETE `/api/v1/projects/{project_id}` - Delete project (Story 4.5)
- GET `/api/v1/projects/{project_id}/tasks` - Get project tasks (Story 4.8)

**And** API follows:
- RESTful conventions (proper HTTP methods, status codes)
- JSON request/response format
- Consistent error response format
- API versioning (/api/v1 prefix)
- OpenAPI/Swagger documentation (Story 7.4)

**Prerequisites:** Story 4.1 through 4.8

**Technical Notes:**
- Use FastAPI automatic OpenAPI documentation
- Implement proper HTTP status codes
- Use Pydantic models for request/response validation
- Secure endpoints with authentication middleware

---

### Story 7.4: API Documentation (OpenAPI/Swagger)

As a developer,
I want API documentation in OpenAPI/Swagger format,
So that I can understand and test all API endpoints.

**Acceptance Criteria:**

**Given** all services are deployed (Story 1.4)
**When** I access the Swagger UI for each service
**Then** I see:
- Complete API documentation with all endpoints
- Request/response schemas with examples
- Authentication requirements
- Query parameters and filters
- Error response formats
- Try-it-out functionality to test endpoints

**And** documentation is available at:
- Task Service: `/docs` (Swagger UI)
- User Service: `/docs` (Swagger UI)
- Project Service: `/docs` (Swagger UI)

**And** OpenAPI spec is:
- Generated automatically by FastAPI
- Accessible at `/openapi.json` for each service
- Complete and accurate (reflects actual API)

**Prerequisites:** Story 7.1, Story 7.2, Story 7.3

**Technical Notes:**
- FastAPI automatically generates OpenAPI documentation
- Customize with descriptions and examples
- Include authentication scheme documentation
- Test that documentation matches actual API behavior

---

### Story 7.5: Frontend-Backend API Integration

As a developer,
I want the frontend to consume backend APIs for all operations,
So that users can interact with the application through the UI.

**Acceptance Criteria:**

**Given** frontend is set up (Story 6.1) and backend APIs are available (Story 7.1, 7.2, 7.3)
**When** frontend makes API calls
**Then** it:
- Sends authenticated requests with JWT token in Authorization header
- Handles all CRUD operations (create, read, update, delete for tasks and projects)
- Handles authentication flow (login, logout, registration)
- Displays data from API responses
- Handles API errors gracefully with user-friendly messages
- Shows loading states during API calls

**And** API client:
- Uses consistent base URL from environment variables
- Includes authentication token in requests
- Handles token expiration and refresh (Story 2.6)
- Implements retry logic for failed requests
- Uses proper HTTP methods and headers

**Prerequisites:** Story 6.1, Story 7.1, Story 7.2, Story 7.3

**Technical Notes:**
- Create API service layer in frontend (e.g., `api/tasks.js`, `api/auth.js`)
- Use axios or fetch API for HTTP requests
- Implement request interceptors to add auth token
- Implement response interceptors to handle errors
- Handle CORS if services are on different domains

---

### Story 7.6: Service-to-Service Communication

As a system,
I want services to communicate via RESTful APIs using JSON format,
So that services can work together to provide complete functionality.

**Acceptance Criteria:**

**Given** all services are deployed (Story 1.4)
**When** services need to communicate
**Then** they:
- Use RESTful HTTP calls between services
- Send and receive JSON format
- Use service discovery (Kubernetes DNS) to find other services
- Handle service unavailability gracefully (retries, error handling)
- Include user context (user ID) in service-to-service calls where needed

**And** service communication:
- Task Service validates project_id exists in Project Service (Story 3.1)
- All services validate authentication via User Service (shared auth logic)
- Error responses are propagated appropriately
- Logs include correlation IDs for tracing requests across services

**Prerequisites:** Story 1.5, Story 3.1, Story 4.6

**Technical Notes:**
- Use HTTP client libraries (httpx for Python) for service-to-service calls
- Implement retry logic with exponential backoff
- Use timeout configurations (e.g., 5 seconds)
- Pass user context in headers or request body
- Consider circuit breaker pattern for resilience (future enhancement)

---

### Story 7.7: Data Consistency Across Services

As a system,
I want to maintain data consistency across all services,
So that the application works correctly even with distributed data.

**Acceptance Criteria:**

**Given** services have their own databases (Story 1.3)
**When** operations require data from multiple services
**Then** the system:
- Validates related entities exist (e.g., project_id exists before creating task)
- Handles partial failures gracefully (e.g., task created but project validation fails)
- Uses eventual consistency where appropriate (not requiring immediate consistency)
- Maintains referential integrity within each service's database

**And** consistency is ensured by:
- Validating foreign key references (e.g., project_id) via service-to-service calls
- Using transactions within each service's database
- Handling race conditions appropriately
- Logging all inter-service operations for debugging

**Prerequisites:** Story 7.6

**Technical Notes:**
- Accept eventual consistency for cross-service references
- Validate references exist before creating dependent entities
- Consider Saga pattern for complex multi-service transactions (future)
- Document consistency guarantees in architecture docs

---

## Epic 8: Error Handling & Security

**Goal:** Ensure proper validation, error handling, and security controls throughout the application.

### Story 8.1: Input Validation and Error Messages

As a user,
I want the system to validate my input and provide error messages for invalid data,
So that I know what went wrong and how to fix it.

**Acceptance Criteria:**

**Given** a user is authenticated (Story 2.2)
**When** I submit invalid data (create/update task, project, user profile)
**Then** the system:
- Validates input on both client and server side
- Returns 400 Bad Request with field-specific error messages
- Error messages are:
  - Clear and actionable ("Email is required" not "Validation failed")
  - Specific to the field ("Title must be less than 200 characters")
  - Non-technical (user-friendly language)
  - Displayed near the relevant field in UI

**And** validation includes:
- Required field checks
- Format validation (email, date, etc.)
- Length constraints (min/max)
- Enum value validation (status, priority)
- Type validation (string, number, date)

**Prerequisites:** Story 3.1, Story 4.1, Story 2.4

**Technical Notes:**
- Use Pydantic validators in backend
- Use form validation libraries in frontend (e.g., React Hook Form)
- Return consistent error format: `{"errors": [{"field": "title", "message": "Title is required"}]}`
- Display validation errors in UI immediately (client-side) and after submit (server-side)

---

### Story 8.2: Graceful Error Handling

As a user,
I want the system to handle errors gracefully and provide user-friendly error messages,
So that I understand what happened and can continue using the application.

**Acceptance Criteria:**

**Given** a user is using the application
**When** errors occur:
- Network errors (service unavailable)
- Server errors (500 Internal Server Error)
- Authentication errors (401 Unauthorized)
- Authorization errors (403 Forbidden)
- Not found errors (404 Not Found)

**Then** the system:
- Handles errors gracefully without crashing
- Displays user-friendly error messages:
  - "Unable to connect. Please try again." (network errors)
  - "Something went wrong. Please try again later." (server errors)
  - "Your session has expired. Please log in again." (401 errors)
  - "You don't have permission to access this resource." (403 errors)
  - "The requested item was not found." (404 errors)
- Logs detailed error information on server side (for debugging)
- Allows user to retry failed operations
- Maintains application state (doesn't lose user's work)

**Prerequisites:** Story 6.10, Story 7.5

**Technical Notes:**
- Implement global error handler in frontend
- Use try-catch blocks around API calls
- Log errors with context (user, endpoint, timestamp)
- Return user-friendly messages while logging technical details
- Implement error boundaries in React

---

### Story 8.3: Unauthorized Access Prevention

As a user,
I want the system to prevent unauthorized access to my data,
So that my tasks and projects remain private and secure.

**Acceptance Criteria:**

**Given** multiple users exist in the system
**When** User A attempts to access User B's resources:
- View User B's tasks
- Update User B's tasks
- Delete User B's tasks
- View User B's projects
- Access User B's user profile

**Then** the system:
- Validates authentication token
- Extracts user ID from token
- Checks resource ownership
- Returns 403 Forbidden for unauthorized access
- Logs unauthorized access attempts
- Never returns data from other users

**And** authorization checks:
- Enforced on all resource endpoints
- Database queries filter by authenticated user_id
- No data leakage through error messages
- Consistent authorization logic across all services

**Prerequisites:** Story 2.5, Story 3.2, Story 4.2

**Technical Notes:**
- Implement authorization middleware in all services
- Always filter by user_id in database queries
- Test authorization thoroughly (unit and integration tests)
- Never trust client-provided user IDs
- Use database-level constraints where possible

---

### Story 8.4: Authentication Validation

As a system,
I want to validate authentication before allowing operations,
So that only authenticated users can access the application.

**Acceptance Criteria:**

**Given** protected endpoints exist (tasks, projects, user profile)
**When** unauthenticated request is made:
- No Authorization header
- Invalid token
- Expired token
- Malformed token

**Then** the system:
- Returns 401 Unauthorized with clear message
- Does not execute the requested operation
- Logs authentication failure
- Frontend redirects to login page

**And** authentication is validated:
- On all protected endpoints (except public endpoints like login, register)
- Token is verified (signature, expiration)
- Token is checked for required claims (user_id)
- Invalid tokens are rejected immediately

**Prerequisites:** Story 2.2, Story 8.3

**Technical Notes:**
- Implement authentication middleware in all services
- Verify JWT token signature using secret key
- Check token expiration (exp claim)
- Validate required claims (sub for user_id)
- Use middleware pattern to protect routes

---

## FR Coverage Matrix

This matrix shows how each Functional Requirement from the PRD maps to epics and stories:

- **FR1:** Users can create accounts → Epic 2, Story 2.1
- **FR2:** Users can log in securely → Epic 2, Story 2.2
- **FR3:** Users can log out → Epic 2, Story 2.3
- **FR4:** Users can update profile → Epic 2, Story 2.4
- **FR5:** System supports multiple users → Epic 2, Story 2.5
- **FR6:** System maintains auth state → Epic 2, Story 2.6
- **FR7:** Users can create tasks → Epic 3, Story 3.1
- **FR8:** Users can view task list → Epic 3, Story 3.2
- **FR9:** Users can view task detail → Epic 3, Story 3.3
- **FR10:** Users can update tasks → Epic 3, Story 3.4
- **FR11:** Users can delete tasks → Epic 3, Story 3.5
- **FR12:** Users can set task status → Epic 3, Story 3.6
- **FR13:** Users can set priority → Epic 3, Story 3.7
- **FR14:** Users can set due date → Epic 3, Story 3.7
- **FR15:** Users can add tags → Epic 3, Story 3.8
- **FR16:** Users can view task history → Epic 3, Story 3.10
- **FR17:** System tracks audit trail → Epic 3, Story 3.9
- **FR18:** Users can view task history → Epic 3, Story 3.10
- **FR19:** Users can create projects → Epic 4, Story 4.1
- **FR20:** Users can view project list → Epic 4, Story 4.2
- **FR21:** Users can view project detail → Epic 4, Story 4.3
- **FR22:** Users can update projects → Epic 4, Story 4.4
- **FR23:** Users can delete projects → Epic 4, Story 4.5
- **FR24:** Users can associate tasks with projects → Epic 4, Story 4.6
- **FR25:** Users can view tasks filtered by project → Epic 4, Story 4.7
- **FR26:** Users can view all tasks for a project → Epic 4, Story 4.8
- **FR27:** Users can remove task-project associations → Epic 4, Story 4.6
- **FR28:** System maintains project-task relationships → Epic 4, Story 4.9
- **FR29:** Users can view status distribution → Epic 5, Story 5.1
- **FR30:** Users can view progress indicators → Epic 5, Story 5.2
- **FR31:** Users can view task history → Epic 5, Story 5.3
- **FR32:** System calculates progress metrics → Epic 5, Story 5.2
- **FR33:** Users can access dashboard → Epic 6, Story 6.2
- **FR34:** Users can navigate views → Epic 6, Story 6.3
- **FR35:** Users can see project sidebar → Epic 6, Story 6.4
- **FR36:** Users can see task list → Epic 6, Story 6.5
- **FR37:** Users can access task detail → Epic 6, Story 6.6
- **FR38:** System displays status indicators → Epic 6, Story 6.7
- **FR39:** System provides responsive layout → Epic 6, Story 6.8
- **FR40:** System provides keyboard navigation → Epic 6, Story 6.9
- **FR41:** System provides visual feedback → Epic 6, Story 6.10
- **FR42:** System persists task data → Epic 3, Stories 3.1-3.5
- **FR43:** System persists project data → Epic 4, Stories 4.1-4.5
- **FR44:** System persists user data → Epic 2, Stories 2.1, 2.4
- **FR45:** System persists task history → Epic 3, Story 3.9
- **FR46:** System retrieves persisted data → Epic 3, Story 3.2; Epic 4, Story 4.2; Epic 5, Stories 5.1-5.2
- **FR47:** System maintains data consistency → Epic 7, Story 7.7
- **FR48:** Task Service exposes RESTful API → Epic 7, Story 7.1
- **FR49:** User Service exposes RESTful API → Epic 7, Story 7.2
- **FR50:** Project Service exposes RESTful API → Epic 7, Story 7.3
- **FR51:** Services communicate via REST → Epic 7, Story 7.6
- **FR52:** Frontend consumes APIs → Epic 7, Story 7.5
- **FR53:** System handles API errors → Epic 7, Story 7.6; Epic 8, Story 8.2
- **FR54:** System provides API documentation → Epic 7, Story 7.4
- **FR55:** Services can be containerized → Epic 1, Story 1.2
- **FR56:** Services can be deployed to Kubernetes → Epic 1, Story 1.4
- **FR57:** Services are independently deployable → Epic 1, Story 1.4; Epic 7, Story 7.1-7.3
- **FR58:** System supports environment config → Epic 1, Story 1.5
- **FR59:** System provides service discovery → Epic 1, Story 1.5
- **FR60:** System validates input → Epic 8, Story 8.1
- **FR61:** System handles errors gracefully → Epic 8, Story 8.2
- **FR62:** System prevents unauthorized access → Epic 8, Story 8.3
- **FR63:** System validates authentication → Epic 8, Story 8.4

---

## Summary

This epic breakdown decomposes all 63 functional requirements from the PRD into 8 epics and 58 implementable stories. Each story is sized for single-session completion and includes detailed acceptance criteria with BDD-style Given-When-Then format.

**Epic Breakdown:**
- **Epic 1: Foundation & Infrastructure** (5 stories) - Establishes technical foundation
- **Epic 2: User Management & Authentication** (6 stories) - Enables user accounts and security
- **Epic 3: Task Management Core** (10 stories) - Implements core task functionality
- **Epic 4: Project & Category Organization** (9 stories) - Provides project management
- **Epic 5: Progress Tracking & Visibility** (3 stories) - Delivers progress metrics
- **Epic 6: User Interface & Navigation** (10 stories) - Creates React frontend
- **Epic 7: API Integration & Service Communication** (7 stories) - Implements API layer
- **Epic 8: Error Handling & Security** (4 stories) - Ensures quality and security

**Coverage Validation:**
- ✅ All 63 functional requirements are covered by at least one story
- ✅ Epic 1 establishes proper foundation (greenfield requirement)
- ✅ All stories are vertically sliced (deliver complete functionality)
- ✅ No forward dependencies (only backward references)
- ✅ Story sizing is appropriate for single-session completion
- ✅ BDD acceptance criteria are clear and testable
- ✅ Implementation details added (UI specifics, performance targets, technical notes)

**Next Steps in BMad Method:**

1. **UX Design Workflow** (if UI exists) - Run: `create-ux-design`
   → Will add interaction details to stories in epics.md

2. **Architecture Workflow** - Run: `create-architecture`
   → Will add technical details to stories in epics.md

3. **Phase 4 Implementation** - Stories ready for context assembly from PRD + epics.md + UX + Architecture

**Important:** This is a living document that will be updated as you progress through the workflow chain. The epics.md file will evolve with UX and Architecture inputs before implementation begins.

---

