# Architecture

## Executive Summary

ToDo is a microservices-based task management application using three independent backend services (Task, User, Project), a React frontend, PostgreSQL databases, and Kubernetes deployment. All architectural decisions are documented here to ensure consistent implementation across AI agents.

## Decision Summary

| Category | Decision | Version | Affects Epics | Rationale |
| -------- | -------- | ------- | ------------- | --------- |
| **Backend Language** | Python | 3.11+ | All backend epics (Epic 1-5, 7-8) | Modern Python with performance improvements, strong ecosystem, excellent for learning |
| **Web Framework** | FastAPI | 0.115+ | All backend epics | Modern async framework, automatic OpenAPI docs, built-in validation, excellent for microservices |
| **Database** | PostgreSQL | 15+ | Epic 1, 2, 3, 4, 5 | Robust ACID database, perfect for microservices per-service pattern, mature ecosystem |
| **ORM** | SQLAlchemy | 2.0+ | Epic 1, 2, 3, 4, 5 | De facto Python ORM, modern async support, excellent query building |
| **Migrations** | Alembic | 1.12+ | Epic 1, 2, 3, 4 | Standard tool for SQL migrations, works seamlessly with SQLAlchemy |
| **Authentication** | JWT (PyJWT) | 2.8+ | Epic 2, 7, 8 | Stateless authentication, enables horizontal scaling, token contains user context |
| **Password Hashing** | Bcrypt | 4.0+ | Epic 2 | Industry standard, automatic salt generation, configurable work factor |
| **Data Validation** | Pydantic | 2.5+ | All backend epics | Built-in to FastAPI, powerful validation, JSON schema generation |
| **HTTP Client (Service-to-Service)** | httpx | 0.25+ | Epic 7 | Modern async HTTP client, compatible with asyncio |
| **Frontend Runtime** | Node.js | 20 LTS | Epic 6 | LTS version ensures stability, good performance for build tools |
| **Frontend Framework** | React | 18.2+ | Epic 6 | Industry leading UI library, strong ecosystem, excellent learning value |
| **Frontend Language** | TypeScript | 5.2+ | Epic 6 | Static typing, catches errors at compile time, excellent IDE support |
| **Router** | React Router | 6.16+ | Epic 6 | Standard routing library, client-side navigation, component-based |
| **Styling** | Tailwind CSS | 3.3+ | Epic 6 | Utility-first CSS, great for rapid development, works with shadcn/ui |
| **Component Library** | shadcn/ui | 0.7+ | Epic 6 | Modern accessible components, built on Radix UI, fully customizable |
| **Form Management** | React Hook Form | 7.47+ | Epic 6 | Lightweight validation, minimal re-renders, works great with TypeScript |
| **HTTP Client (Frontend)** | Axios | 1.5+ | Epic 6, 7 | Promise-based HTTP client, request/response interceptors, easy configuration |
| **State Management** | React Context API | Built-in | Epic 6 | Sufficient for MVP scope, no external dependency, can upgrade to Redux if needed |
| **Build Tool** | Vite | 4.4+ | Epic 1, 6 | Lightning-fast build tool, native ES modules, excellent dev experience |
| **Testing (Backend)** | pytest | 7.4+ | All epics | Industry standard, simple and powerful, works with async code |
| **Testing (Frontend)** | Vitest | 0.34+ | Epic 6 | Lightning-fast, Jest-compatible API, works with Vite |
| **Container Runtime** | Docker | 24+ | Epic 1 | Industry standard containerization, reproducible builds |
| **Orchestration** | Kubernetes | 1.27+ | Epic 1 | Industry standard, learning objective, great for microservices |
| **API Pattern** | REST | N/A | Epic 7 | Industry standard, simple HTTP/JSON, easy to test and debug |
| **API Format** | JSON | N/A | Epic 7 | Standard format, widely supported, easy to parse |
| **Database Pattern** | Database per Service | N/A | Epic 1, 2, 3, 4 | Each service owns its data, prevents tight coupling, supports independent scaling |
| **Architecture Pattern** | Microservices | N/A | All epics | Independent deployable services, clear boundaries, supports learning objectives |
| **Deployment Target** | Kubernetes | 1.27+ | Epic 1 | Learning objective, cloud-native approach, supports future scaling |

## Project Structure

```
todo/
├── user-service/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── user.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   └── auth.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── users.py
│   │   │   └── auth.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   └── user_service.py
│   │   ├── database.py
│   │   └── dependencies.py
│   ├── alembic/
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── task-service/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── task.py
│   │   │   ├── tag.py
│   │   │   └── task_history.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── task.py
│   │   │   └── stats.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── tasks.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── task_service.py
│   │   │   └── project_validator.py
│   │   ├── database.py
│   │   └── dependencies.py
│   ├── alembic/
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── project-service/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── project.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── project.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── projects.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   └── project_service.py
│   │   ├── database.py
│   │   └── dependencies.py
│   ├── alembic/
│   │   ├── versions/
│   │   ├── env.py
│   │   └── script.py.mako
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── public/
│   │   ├── index.html
│   │   └── favicon.ico
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/
│   │   │   │   ├── Header.tsx
│   │   │   │   ├── Sidebar.tsx
│   │   │   │   └── Layout.tsx
│   │   │   ├── dashboard/
│   │   │   │   ├── Dashboard.tsx
│   │   │   │   ├── ProgressIndicators.tsx
│   │   │   │   └── TaskStats.tsx
│   │   │   ├── tasks/
│   │   │   │   ├── TaskList.tsx
│   │   │   │   ├── TaskCard.tsx
│   │   │   │   ├── TaskDetail.tsx
│   │   │   │   ├── TaskForm.tsx
│   │   │   │   └── TaskHistory.tsx
│   │   │   ├── projects/
│   │   │   │   ├── ProjectSidebar.tsx
│   │   │   │   ├── ProjectDetail.tsx
│   │   │   │   └── ProjectForm.tsx
│   │   │   └── auth/
│   │   │       ├── Login.tsx
│   │   │       ├── Register.tsx
│   │   │       └── ProtectedRoute.tsx
│   │   ├── pages/
│   │   │   ├── HomePage.tsx
│   │   │   ├── DashboardPage.tsx
│   │   │   ├── TasksPage.tsx
│   │   │   ├── ProjectsPage.tsx
│   │   │   └── NotFoundPage.tsx
│   │   ├── services/
│   │   │   ├── api/
│   │   │   │   ├── client.ts
│   │   │   │   ├── auth.ts
│   │   │   │   ├── tasks.ts
│   │   │   │   └── projects.ts
│   │   │   └── auth.ts
│   │   ├── hooks/
│   │   │   ├── useAuth.ts
│   │   │   ├── useTasks.ts
│   │   │   └── useProjects.ts
│   │   ├── context/
│   │   │   ├── AuthContext.tsx
│   │   │   └── AppContext.tsx
│   │   ├── types/
│   │   │   └── index.ts
│   │   ├── utils/
│   │   │   ├── constants.ts
│   │   │   ├── formatters.ts
│   │   │   └── validators.ts
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── index.tsx
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── Dockerfile
│   └── .env.example
├── k8s/
│   ├── 00-namespace.yaml
│   ├── 01-configmaps.yaml
│   ├── 02-secrets.yaml
│   ├── 03-databases.yaml
│   ├── 04-user-service.yaml
│   ├── 05-task-service.yaml
│   ├── 06-project-service.yaml
│   └── 07-frontend.yaml
└── docs/
    ├── architecture.md
    ├── database-schema.md
    ├── api-specification.md
    ├── deployment-guide.md
    ├── technology-stack.md
    ├── PRD.md
    ├── epics.md
    └── ux-design-specification.md
```

## Epic to Architecture Mapping

| Epic | Architecture Component | Location | Notes |
|------|------------------------|----------|-------|
| **Epic 1: Foundation & Infrastructure** | Project setup, Docker, K8s | Root, k8s/, all services | Establishes technical foundation |
| **Epic 2: User Management & Authentication** | User Service | user-service/app/ | Authentication, user profiles, JWT |
| **Epic 3: Task Management Core** | Task Service | task-service/app/ | Task CRUD, status, history, tags |
| **Epic 4: Project & Category Organization** | Project Service | project-service/app/ | Project management, task associations |
| **Epic 5: Progress Tracking & Visibility** | Task Service (stats endpoints) | task-service/app/routes/tasks.py | Status distribution, progress metrics |
| **Epic 6: User Interface & Navigation** | Frontend | frontend/src/ | React components, pages, routing |
| **Epic 7: API Integration & Service Communication** | All services | All service routes, frontend services/api/ | REST APIs, service-to-service calls |
| **Epic 8: Error Handling & Security** | All services | All services (middleware, validation) | Input validation, auth, error handling |

## Technology Stack Details

### Core Technologies

**Backend Stack:**
- Python 3.11+ (LTS through October 2027)
- FastAPI 0.115+ (modern async web framework)
- PostgreSQL 15+ (robust relational database)
- SQLAlchemy 2.0+ (ORM with async support)
- Alembic 1.12+ (database migrations)
- PyJWT 2.8+ (JWT token handling)
- Bcrypt 4.0+ (password hashing)
- Pydantic 2.5+ (data validation)
- httpx 0.25+ (async HTTP client for service-to-service)

**Frontend Stack:**
- Node.js 20 LTS (runtime)
- React 18.2+ (UI library)
- TypeScript 5.2+ (type safety)
- React Router 6.16+ (routing)
- Tailwind CSS 3.3+ (styling)
- shadcn/ui 0.7+ (component library)
- React Hook Form 7.47+ (form management)
- Axios 1.5+ (HTTP client)
- Vite 4.4+ (build tool)

**DevOps Stack:**
- Docker 24+ (containerization)
- Kubernetes 1.27+ (orchestration)

### Integration Points

**Frontend ↔ Backend:**
- REST API communication via HTTP/JSON
- Base URL: `http://localhost:8001` (Task), `8002` (User), `8003` (Project) in development
- Authentication via JWT tokens in Authorization header
- CORS enabled for development

**Service-to-Service:**
- Task Service → Project Service: Validates project_id exists
- Task Service → User Service: Validates authentication (shared middleware pattern)
- All services use Kubernetes DNS for discovery: `{service-name}.todo.svc.cluster.local`

**Database Connections:**
- Each service connects to its own PostgreSQL database
- Connection strings via environment variables
- Connection pooling configured (10 connections, max overflow 20)

## Implementation Patterns

These patterns ensure consistent implementation across all AI agents:

### Naming Patterns

**API Routes:**
- Use plural nouns: `/api/v1/tasks`, `/api/v1/users`, `/api/v1/projects`
- Use kebab-case for multi-word: `/api/v1/task-history` (if needed)
- Route parameters: Use `{id}` format: `/api/v1/tasks/{task_id}`

**Database Tables:**
- Use lowercase, plural nouns: `users`, `tasks`, `projects`, `tags`, `task_tags`, `task_history`
- Column names: Use snake_case: `user_id`, `created_at`, `updated_at`
- Foreign keys: Use `{table}_id` format: `user_id`, `project_id`, `task_id`

**Python Files:**
- Use snake_case: `user_service.py`, `task_service.py`, `auth_service.py`
- Model files: Match table name: `user.py`, `task.py`, `project.py`
- Route files: Match resource: `users.py`, `tasks.py`, `projects.py`

**React Components:**
- Use PascalCase: `TaskList.tsx`, `TaskCard.tsx`, `UserProfile.tsx`
- File names match component names: `TaskList.tsx` contains `TaskList` component
- Hooks: Use `use` prefix: `useAuth.ts`, `useTasks.ts`, `useProjects.ts`

**TypeScript Types:**
- Use PascalCase: `Task`, `User`, `Project`, `TaskStatus`, `TaskPriority`
- Interfaces: Use `I` prefix optional, prefer types: `type Task = {...}`

### Structure Patterns

**Backend Organization:**
- Models in `app/models/` directory
- Schemas (Pydantic) in `app/schemas/` directory
- Routes in `app/routes/` directory
- Services (business logic) in `app/services/` directory
- Database connection in `app/database.py`
- Dependencies (auth, etc.) in `app/dependencies.py`

**Frontend Organization:**
- Components organized by feature: `components/tasks/`, `components/projects/`, `components/auth/`
- Pages in `pages/` directory
- API clients in `services/api/` directory
- Custom hooks in `hooks/` directory
- Context providers in `context/` directory
- Types in `types/index.ts`
- Utilities in `utils/` directory

**Test Organization:**
- Backend: Tests co-located with code: `app/tests/` or `tests/` at service root
- Frontend: Tests co-located: `*.test.tsx` or `*.test.ts` next to component
- Test files: `test_user_service.py`, `TaskList.test.tsx`

### Format Patterns

**API Request Format:**
```json
{
  "field": "value"
}
```

**API Success Response Format:**
```json
{
  "data": { /* actual response data */ },
  "error": null,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**API Error Response Format:**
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

**Date Format:**
- Store in database: UTC timestamps (TIMESTAMP type)
- API responses: ISO 8601 strings: `"2025-11-16T10:30:00Z"`
- Frontend display: Convert to user's timezone, format as: `"Nov 16, 2025"` or `"2025-11-16"`

**JWT Token Format:**
- Header: `Authorization: Bearer <token>`
- Token payload: `{"sub": "user_id_uuid", "exp": 1700000000, "iat": 1699913600}`
- Expiration: 24 hours for MVP

### Communication Patterns

**Service-to-Service HTTP Calls:**
- Use httpx async client
- Include timeout: 5 seconds
- Retry logic: 3 attempts with exponential backoff
- Include user context in headers: `X-User-ID: {user_id}` (if needed)
- Log all inter-service calls with correlation ID

**Frontend API Calls:**
- Use Axios with interceptors
- Add JWT token to all requests: `Authorization: Bearer {token}`
- Handle 401 errors: Clear token, redirect to login
- Show loading states for operations > 500ms
- Implement retry logic for network errors

**Error Propagation:**
- Service errors return appropriate HTTP status codes
- Frontend displays user-friendly error messages
- Technical details logged on server, not exposed to client

### Lifecycle Patterns

**Loading States:**
- Show loading spinner for API calls > 500ms
- Use optimistic updates where appropriate (e.g., task status change)
- Disable buttons during processing to prevent double-submission

**Error Recovery:**
- Network errors: Show retry button
- Validation errors: Display inline near form fields
- Server errors: Show generic message, log details
- Authentication errors: Redirect to login

**Retry Logic:**
- Service-to-service: 3 retries with exponential backoff (1s, 2s, 4s)
- Frontend API calls: 2 retries for network errors only
- No retries for 4xx errors (client errors)

### Location Patterns

**API Route Structure:**
- Base path: `/api/v1/`
- Resources: `/api/v1/{resource}` (e.g., `/api/v1/tasks`)
- Nested resources: `/api/v1/{resource}/{id}/{sub-resource}` (e.g., `/api/v1/tasks/{task_id}/history`)
- Stats/aggregations: `/api/v1/{resource}/stats/{metric}` (e.g., `/api/v1/tasks/stats/status`)

**Static Assets:**
- Frontend static files: `frontend/public/`
- Images: `frontend/public/images/` (if needed)
- Favicon: `frontend/public/favicon.ico`

**Configuration Files:**
- Environment variables: `.env` files (not committed)
- Example env files: `.env.example` (committed)
- Kubernetes config: `k8s/` directory

## Consistency Rules

### Naming Conventions

**Database:**
- Tables: lowercase, plural (`users`, `tasks`, `projects`)
- Columns: snake_case (`user_id`, `created_at`, `updated_at`)
- Indexes: `idx_{table}_{column}` (e.g., `idx_tasks_user_id`)
- Foreign keys: `{referenced_table}_id` (e.g., `user_id`, `project_id`)

**Python:**
- Files: snake_case (`user_service.py`)
- Classes: PascalCase (`UserService`, `TaskModel`)
- Functions: snake_case (`create_user`, `get_task_by_id`)
- Constants: UPPER_SNAKE_CASE (`MAX_TASK_TITLE_LENGTH = 200`)

**TypeScript/React:**
- Files: PascalCase for components (`TaskList.tsx`), camelCase for utilities (`formatters.ts`)
- Components: PascalCase (`TaskList`, `UserProfile`)
- Functions: camelCase (`fetchTasks`, `handleSubmit`)
- Types/Interfaces: PascalCase (`Task`, `User`, `TaskStatus`)
- Constants: UPPER_SNAKE_CASE (`API_BASE_URL`)

### Code Organization

**Backend Services:**
- One FastAPI app per service (`app/main.py`)
- Routes registered in main app
- Business logic in service classes
- Database models in `models/` directory
- Pydantic schemas in `schemas/` directory

**Frontend:**
- One component per file
- Related components in feature directories
- Shared components in `components/common/`
- API clients in `services/api/`
- Custom hooks in `hooks/`

### Error Handling

**Backend:**
- Use FastAPI HTTPException for errors
- Return consistent error format (see Format Patterns)
- Log errors with context (user_id, request_id, timestamp)
- Never expose internal errors to client

**Frontend:**
- Try-catch around all API calls
- Display user-friendly error messages
- Log technical details to console (development only)
- Use error boundaries for React component errors

### Logging Strategy

**Backend:**
- Use Python logging module
- Log level: INFO for normal operations, ERROR for exceptions
- Format: `timestamp | level | service | request_id | user_id | message | context`
- Example: `2025-11-16 10:30:00 | INFO | task-service | req-123 | user-456 | Task created | {task_id: "task-789"}`

**Frontend:**
- Console.log for development debugging
- No logging in production (remove console.logs)
- Use error tracking service (future: Sentry integration)

## Data Architecture

### Database Schema

**User Service Database (`users_db`):**
- `users` table: id (UUID), email (VARCHAR), password_hash (VARCHAR), name (VARCHAR), created_at, updated_at, deleted_at

**Task Service Database (`tasks_db`):**
- `tasks` table: id (UUID), user_id (UUID), project_id (UUID nullable), title (VARCHAR), description (TEXT), status (VARCHAR), priority (VARCHAR), due_date (DATE), created_at, updated_at, deleted_at
- `tags` table: id (UUID), name (VARCHAR unique)
- `task_tags` table: id (UUID), task_id (UUID), tag_id (UUID)
- `task_history` table: id (UUID), task_id (UUID), user_id (UUID), field_name (VARCHAR), old_value (TEXT), new_value (TEXT), change_type (VARCHAR), timestamp

**Project Service Database (`projects_db`):**
- `projects` table: id (UUID), user_id (UUID), name (VARCHAR), description (TEXT), created_at, updated_at, deleted_at

### Data Relationships

- Tasks belong to Users (user_id foreign key, validated via API)
- Tasks can belong to Projects (project_id, validated via Project Service API)
- Tasks have many Tags (many-to-many via task_tags)
- Task History tracks all task changes (one-to-many: task → history)
- Projects belong to Users (user_id, validated via API)

### Data Isolation

- All queries MUST include `WHERE user_id = {authenticated_user_id}` filter
- User context extracted from JWT token
- Never trust client-provided user_id
- Database-level filtering prevents cross-user data access

## API Contracts

### Request/Response Standards

**Base URL:** `/api/v1`

**Authentication:**
- Header: `Authorization: Bearer <jwt_token>`
- Required for all endpoints except: `POST /users/register`, `POST /auth/login`

**HTTP Methods:**
- GET: Retrieve resources
- POST: Create resources
- PATCH: Partial update resources
- DELETE: Delete resources (soft delete)

**Status Codes:**
- 200: Success (GET, PATCH)
- 201: Created (POST)
- 204: No Content (DELETE)
- 400: Bad Request (validation errors)
- 401: Unauthorized (missing/invalid token)
- 403: Forbidden (authorization failure)
- 404: Not Found (resource doesn't exist)
- 409: Conflict (e.g., email already exists)
- 500: Internal Server Error

**Pagination:**
- Query params: `?limit=50&offset=0`
- Default limit: 50, max: 100
- Response includes: `{"items": [...], "pagination": {"total": 100, "limit": 50, "offset": 0, "has_more": true}}`

### Endpoint Specifications

See `docs/api-specification.md` for complete endpoint documentation.

## Security Architecture

### Authentication

- JWT tokens issued by User Service on login
- Token contains: user_id (sub claim), expiration (exp), issued at (iat)
- Token signed with secret key (stored in Kubernetes Secret)
- Token expiration: 24 hours for MVP
- Token validation middleware on all protected endpoints

### Authorization

- User isolation: All queries filter by authenticated user_id
- Resource ownership checks before any operation
- 403 Forbidden returned for unauthorized access attempts
- Authorization enforced at database query level

### Password Security

- Passwords hashed with bcrypt (salt rounds >= 12)
- Never store or log plain text passwords
- Password complexity requirements: min 8 chars, 1 uppercase, 1 lowercase, 1 number, 1 special character

### Data Protection

- All API communication over HTTPS in production
- Database credentials in Kubernetes Secrets
- JWT secret key in Kubernetes Secret
- User data isolated by user_id (no cross-user access)

## Performance Considerations

### Database Optimization

- Indexes on: user_id, status, priority, due_date, project_id, created_at
- Composite indexes: (user_id, status) for common queries
- Connection pooling: 10 connections, max overflow 20
- Query optimization: Avoid N+1 queries, use joins appropriately

### API Performance

- Pagination for large result sets (default 50, max 100)
- Response caching where appropriate (project list, stats)
- Compression (gzip) for large responses
- Target: < 500ms API response time

### Frontend Performance

- Code splitting and lazy loading
- Image optimization
- CSS/JS minification
- Browser caching strategies
- Target: < 3 seconds dashboard load time

## Deployment Architecture

### Kubernetes Deployment

**Namespace:** `todo` (development), `todo-prod` (production)

**Services:**
- User Service: Port 8002, 1 replica (MVP)
- Task Service: Port 8001, 1 replica (MVP)
- Project Service: Port 8003, 1 replica (MVP)
- Frontend: Port 80, 1 replica (MVP)

**Databases:**
- User DB: PostgreSQL StatefulSet, PersistentVolume
- Task DB: PostgreSQL StatefulSet, PersistentVolume
- Project DB: PostgreSQL StatefulSet, PersistentVolume

**Configuration:**
- ConfigMaps: Non-sensitive configuration (service URLs, timeouts)
- Secrets: Database passwords, JWT secret key

**Service Discovery:**
- Kubernetes DNS: `{service-name}.todo.svc.cluster.local`
- Environment variables for service URLs

### Container Images

- All services containerized with Docker
- Multi-stage builds for optimization
- Health check endpoints: `/health` on all services
- Images tagged with versions: `todo-user-service:v1.0.0`

## Development Environment

### Prerequisites

- Python 3.11+ installed
- Node.js 20 LTS installed
- Docker Desktop with Kubernetes enabled (or Minikube/Kind)
- kubectl v1.27+ installed
- Git for version control

### Setup Commands

```bash
# Backend services (repeat for each service)
cd user-service
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt

# Frontend
cd frontend
npm install

# Database migrations (for each service)
cd user-service
alembic upgrade head

# Docker builds
docker build -t todo-user-service:latest ./user-service
docker build -t todo-task-service:latest ./task-service
docker build -t todo-project-service:latest ./project-service
docker build -t todo-frontend:latest ./frontend

# Kubernetes deployment
kubectl apply -f k8s/
```

## Architecture Decision Records (ADRs)

### ADR-001: Microservices Architecture

**Decision:** Use microservices architecture with three independent services (Task, User, Project)

**Rationale:**
- Aligns with learning objectives (learn microservices patterns)
- Enables independent scaling of services
- Supports future feature expansion without monolithic constraints
- Clear service boundaries aligned with domain (tasks, users, projects)

**Alternatives Considered:**
- Monolithic: Simpler for MVP but conflicts with learning goals
- Serverless: Less educational value, vendor lock-in

### ADR-002: RESTful APIs

**Decision:** Use REST APIs for all service-to-service and frontend-backend communication

**Rationale:**
- Industry standard, widely understood
- Simple HTTP/JSON protocol
- Easy to test and debug
- Good fit for MVP scope

**Alternatives Considered:**
- GraphQL: More complex, provides less learning value for this project
- gRPC: Steeper learning curve, not necessary for MVP performance

### ADR-003: JWT Authentication

**Decision:** Use JWT tokens for stateless authentication

**Rationale:**
- Stateless design enables horizontal scaling
- Fits well with microservices architecture
- Token contains user context (no database lookup needed)
- Simple to implement and test

**Alternatives Considered:**
- Session-based: Requires shared session store, less scalable
- OAuth: Overkill for single-user MVP

### ADR-004: Database per Service

**Decision:** Use separate PostgreSQL database per service

**Rationale:**
- Each service owns its data (database per service pattern)
- Prevents tight coupling between services
- Services can scale database independently
- Supports future data model changes without affecting other services

**Alternatives Considered:**
- Shared database: Creates tight coupling, conflicts with microservices principle
- NoSQL: Unnecessary complexity for this data model

### ADR-005: Kubernetes Deployment

**Decision:** Deploy all services to Kubernetes

**Rationale:**
- Learning objective: Hands-on Kubernetes experience
- Container orchestration handles scaling, health checks, rolling updates
- Cloud-native approach
- Supports future multi-replica deployments

**Alternatives Considered:**
- Docker Compose: Simpler but doesn't teach Kubernetes
- Manual VM deployment: No orchestration benefits

### ADR-006: React with TypeScript

**Decision:** Use React 18+ with TypeScript for frontend

**Rationale:**
- Industry standard UI library
- TypeScript provides type safety and better developer experience
- Strong ecosystem and learning value
- Excellent for building modern web applications

**Alternatives Considered:**
- Vue.js: Less popular, smaller ecosystem
- Plain JavaScript: No type safety, more error-prone

### ADR-007: FastAPI Framework

**Decision:** Use FastAPI for all backend services

**Rationale:**
- Modern Python web framework with async support
- Automatic OpenAPI/Swagger documentation
- Built-in request validation with Pydantic
- Excellent performance and developer experience
- Great for microservices

**Alternatives Considered:**
- Django: More heavyweight, better for monoliths
- Flask: Less modern, no built-in async support

---

_Generated by BMAD Decision Architecture Workflow v1.0_
_Date: 2025-11-16_
_For: Indu_
