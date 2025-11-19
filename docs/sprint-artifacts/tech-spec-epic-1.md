# Epic Technical Specification: Foundation & Infrastructure

Date: 2025-11-16
Author: Indu
Epic ID: 1
Status: Draft

---

## Overview

Epic 1: Foundation & Infrastructure establishes the technical foundation for the ToDo microservices application. This epic creates the project structure, containerization setup, database configuration, Kubernetes deployment manifests, and service discovery mechanisms that enable all subsequent development work.

This epic is critical as it provides the infrastructure layer that all other epics depend on. It implements the core architectural decisions documented in the Architecture document, including the microservices pattern, database-per-service approach, and Kubernetes deployment strategy.

The epic addresses functional requirements FR55-FR59 (Deployment & Infrastructure) and establishes the foundation for all other functional requirements to be implemented in subsequent epics.

## Objectives and Scope

**In Scope:**
- Project repository structure with separate directories for each microservice (task-service, user-service, project-service) and frontend
- Docker containerization for all services (Task, User, Project services and Frontend)
- PostgreSQL database setup and configuration for each service
- Kubernetes deployment manifests (Deployments, Services, ConfigMaps, Secrets, StatefulSets)
- Service discovery and configuration management using Kubernetes DNS and ConfigMaps
- Environment-specific configuration support (development, production)
- Health check endpoints for all services
- Database migration tool setup (Alembic) for schema management

**Out of Scope:**
- Application business logic (handled in Epics 2-8)
- Frontend UI components (handled in Epic 6)
- API endpoint implementation (handled in Epics 2-5, 7-8)
- Authentication logic (handled in Epic 2)
- Task/Project management features (handled in Epics 3-4)
- CI/CD pipeline integration (deferred to post-MVP)
- Advanced monitoring and observability (deferred to post-MVP)

## System Architecture Alignment

This epic implements the foundational architecture components defined in the Architecture document:

**Microservices Pattern:** Establishes three independent services (Task, User, Project) with clear boundaries, each in its own directory with independent deployment capabilities.

**Database per Service:** Sets up separate PostgreSQL databases for each service (task-db, user-db, project-db), implementing the database-per-service pattern to ensure service independence.

**Containerization:** All services are containerized using Docker with multi-stage builds, following Docker best practices for security and optimization.

**Kubernetes Deployment:** Creates Kubernetes manifests for all services, databases, and frontend, enabling cloud-native deployment with service discovery, configuration management, and health monitoring.

**Technology Stack Alignment:**
- Python 3.11+ with FastAPI for backend services
- React 18.2+ with TypeScript for frontend
- PostgreSQL 15+ for databases
- Docker 24+ for containerization
- Kubernetes 1.27+ for orchestration
- Alembic 1.12+ for database migrations

**Project Structure:** Implements the directory structure defined in Architecture document, ensuring consistent organization across all services.

## Detailed Design

### Services and Modules

**Backend Services (Python/FastAPI):**

| Service | Port | Directory | Responsibilities | Database |
|---------|------|-----------|------------------|----------|
| Task Service | 8001 | `task-service/` | Task CRUD operations, status tracking, history (future) | `tasks_db` |
| User Service | 8002 | `user-service/` | User authentication, profile management (future) | `users_db` |
| Project Service | 8003 | `project-service/` | Project/category management (future) | `projects_db` |

**Frontend Service:**
- **React Application**: Port 80 (production), Port 3000 (development)
- **Directory**: `frontend/`
- **Responsibilities**: User interface, API consumption, state management
- **Build Tool**: Vite 4.4+

**Database Services:**
- **PostgreSQL StatefulSets**: One per service (task-db, user-db, project-db)
- **Storage**: PersistentVolumes for data persistence
- **Port**: 5432 (standard PostgreSQL)

**Module Structure (per backend service):**
```
{service-name}/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database connection and session management
│   ├── dependencies.py      # Shared dependencies (auth, etc.)
│   ├── models/              # SQLAlchemy models (empty initially)
│   ├── schemas/             # Pydantic schemas (empty initially)
│   ├── routes/              # API routes (health endpoint only)
│   └── services/            # Business logic (empty initially)
├── alembic/                 # Database migration tool
│   ├── versions/            # Migration files
│   ├── env.py
│   └── script.py.mako
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
├── Dockerfile               # Container definition
└── .env.example             # Environment variable template
```

**Frontend Module Structure:**
```
frontend/
├── public/                  # Static assets
├── src/
│   ├── components/          # React components (empty initially)
│   ├── pages/              # Page components (empty initially)
│   ├── services/            # API clients (empty initially)
│   ├── hooks/              # Custom hooks (empty initially)
│   ├── context/            # Context providers (empty initially)
│   ├── types/              # TypeScript types (empty initially)
│   ├── utils/              # Utility functions (empty initially)
│   ├── App.tsx             # Root component
│   └── index.tsx           # Entry point
├── package.json            # Node.js dependencies
├── tsconfig.json           # TypeScript configuration
├── vite.config.ts          # Vite configuration
├── tailwind.config.js      # Tailwind CSS configuration
├── Dockerfile              # Container definition
└── .env.example            # Environment variable template
```

### Data Models and Contracts

**Initial Database Schemas (Empty - ready for models):**

**User Service Database (`users_db`):**
- Schema ready for `users` table (to be created in Epic 2)
- Alembic migrations configured and ready

**Task Service Database (`tasks_db`):**
- Schema ready for `tasks`, `tags`, `task_tags`, `task_history` tables (to be created in Epic 3)
- Alembic migrations configured and ready

**Project Service Database (`projects_db`):**
- Schema ready for `projects` table (to be created in Epic 4)
- Alembic migrations configured and ready

**Database Connection Contracts:**
- Connection string format: `postgresql://{user}:{password}@{host}:{port}/{database}`
- Connection pooling: 10 connections, max overflow 20
- Environment variables: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

### APIs and Interfaces

**Health Check Endpoints (implemented in this epic):**

| Service | Endpoint | Method | Response |
|---------|----------|--------|----------|
| Task Service | `/health` | GET | `{"status": "healthy", "service": "task-service"}` |
| User Service | `/health` | GET | `{"status": "healthy", "service": "user-service"}` |
| Project Service | `/health` | GET | `{"status": "healthy", "service": "project-service"}` |

**Service Discovery Interface:**
- Kubernetes DNS: `{service-name}.todo.svc.cluster.local`
- Environment variables: `TASK_SERVICE_URL`, `USER_SERVICE_URL`, `PROJECT_SERVICE_URL`
- Default ports: Task (8001), User (8002), Project (8003)

**Configuration Interface:**
- ConfigMaps: Non-sensitive configuration (service URLs, timeouts, feature flags)
- Secrets: Sensitive data (database passwords, JWT secrets)
- Environment variables: Service-specific configuration

### Workflows and Sequencing

**Development Workflow:**
1. Developer sets up local environment (Python 3.11+, Node.js 20 LTS, Docker, kubectl)
2. Developer initializes project structure (Story 1.1)
3. Developer creates Dockerfiles for all services (Story 1.2)
4. Developer sets up PostgreSQL databases (Story 1.3)
5. Developer creates Kubernetes manifests (Story 1.4)
6. Developer configures service discovery (Story 1.5)
7. Developer builds Docker images: `docker build -t todo-{service}:latest ./{service}`
8. Developer applies Kubernetes manifests: `kubectl apply -f k8s/`
9. Developer verifies all pods are running: `kubectl get pods -n todo`
10. Developer verifies health checks: `curl http://localhost:{port}/health`

**Deployment Workflow:**
1. Build Docker images for all services
2. Tag images with version: `docker tag todo-{service}:latest todo-{service}:v1.0.0`
3. Apply Kubernetes ConfigMaps and Secrets
4. Apply database StatefulSets (creates persistent volumes)
5. Wait for databases to be ready
6. Run database migrations (via init containers or manual)
7. Apply service Deployments
8. Apply Services (exposes services internally)
9. Apply Ingress (if external access needed)
10. Verify all pods are healthy: `kubectl get pods -n todo`
11. Verify service connectivity: Test health endpoints

**Service Startup Sequence:**
1. Database StatefulSets start first (foundation)
2. Services start and connect to databases
3. Services register health check endpoints
4. Kubernetes Services route traffic to healthy pods
5. Frontend starts and connects to backend services

## Non-Functional Requirements

### Performance

**NFR1 (from PRD):** API responses should be returned within 500ms for standard operations
- **Epic 1 Impact:** Health check endpoints must respond within 100ms
- **Target:** Health check response time < 100ms

**NFR4 (from PRD):** Dashboard should load and display initial view within 3 seconds
- **Epic 1 Impact:** Frontend container must start and serve static files efficiently
- **Target:** Frontend container startup < 30 seconds, static file serving < 50ms

**Infrastructure Performance:**
- Docker image build time: < 5 minutes per service
- Kubernetes pod startup time: < 60 seconds
- Database connection establishment: < 2 seconds

### Security

**NFR5 (from PRD):** User passwords must be securely hashed (not applicable to Epic 1, but infrastructure supports it)
- **Epic 1 Impact:** Secrets management via Kubernetes Secrets for future password storage

**NFR7 (from PRD):** All API communications must use HTTPS in production
- **Epic 1 Impact:** Infrastructure ready for HTTPS (Ingress configuration supports TLS)

**Infrastructure Security:**
- Docker images use non-root users
- Kubernetes Secrets for sensitive data (database passwords, JWT secrets)
- Network policies (optional for MVP, can be added later)
- Container image scanning (recommended but not required for MVP)

### Reliability/Availability

**NFR17 (from PRD):** System must handle errors gracefully without losing user data
- **Epic 1 Impact:** PersistentVolumes ensure database data survives pod restarts
- **Implementation:** StatefulSets with PersistentVolumeClaims for all databases

**NFR18 (from PRD):** System must provide data persistence with no data loss under normal operation
- **Epic 1 Impact:** PostgreSQL StatefulSets with persistent storage
- **Implementation:** PersistentVolumes with appropriate storage class

**Infrastructure Reliability:**
- Health check probes (liveness and readiness) on all services
- Automatic pod restart on failure
- Database data persistence across pod restarts
- Service availability: Services remain accessible during individual pod failures (if multiple replicas)

### Observability

**Logging Requirements:**
- All services log to stdout/stderr (Kubernetes captures automatically)
- Log format: `timestamp | level | service | message`
- Log levels: INFO for normal operations, ERROR for exceptions

**Health Monitoring:**
- Health check endpoints: `/health` on all services
- Kubernetes liveness probes: Check `/health` every 30 seconds
- Kubernetes readiness probes: Check `/health` every 10 seconds

**Metrics (Future):**
- Infrastructure ready for Prometheus metrics (can be added in post-MVP)
- No metrics collection required for MVP

## Dependencies and Integrations

**Python Dependencies (Backend Services):**
- `fastapi>=0.115.0` - Web framework
- `uvicorn[standard]>=0.30.0` - ASGI server
- `sqlalchemy>=2.0.0` - ORM
- `alembic>=1.12.0` - Database migrations
- `psycopg2-binary>=2.9.9` - PostgreSQL driver
- `pydantic>=2.5.0` - Data validation
- `python-dotenv>=1.0.0` - Environment variable management

**Node.js Dependencies (Frontend):**
- `react>=18.2.0` - UI library
- `react-dom>=18.2.0` - React DOM renderer
- `typescript>=5.2.0` - TypeScript compiler
- `vite>=4.4.0` - Build tool
- `tailwindcss>=3.3.0` - CSS framework
- `@radix-ui/react-*` - UI primitives (via shadcn/ui)
- `axios>=1.5.0` - HTTP client

**Infrastructure Dependencies:**
- Docker 24+ (container runtime)
- Kubernetes 1.27+ (orchestration)
- kubectl 1.27+ (Kubernetes CLI)
- PostgreSQL 15+ (database)

**External Services:**
- Kubernetes cluster (local: Docker Desktop, Minikube, Kind, or cloud: GKE, EKS, AKS)
- Container registry (optional for MVP, can use local images)

**No External API Dependencies:**
- All services are self-contained
- No third-party API integrations required

## Acceptance Criteria (Authoritative)

**AC1.1:** Project repository structure is created with separate directories for task-service, user-service, project-service, and frontend, each with proper Python/Node.js project structure, configuration files, and README documentation.

**AC1.2:** All services have Dockerfiles that build successfully, use appropriate base images, install dependencies, copy application code, expose correct ports, and include health check configurations.

**AC1.3:** PostgreSQL databases are configured for each service with connection strings via environment variables, Alembic migration tool is set up, and initial empty schema migrations are created.

**AC1.4:** Kubernetes manifests are created for all services (Deployments, Services, ConfigMaps, Secrets), databases (StatefulSets), and frontend, with proper resource limits, health probes, and service discovery configuration.

**AC1.5:** Service discovery is configured using Kubernetes DNS, environment variables are set for inter-service communication, and services can resolve each other using service names.

**AC1.6:** All services can be built as Docker images and deployed to Kubernetes successfully, with all pods running and health check endpoints responding.

**AC1.7:** Environment-specific configuration is supported via ConfigMaps and Secrets, allowing different settings for development and production environments.

**AC1.8:** Database data persists across pod restarts using PersistentVolumes, ensuring no data loss during normal operations.

## Traceability Mapping

| Acceptance Criteria | PRD Functional Requirements | Architecture Components | Stories | Test Approach |
|-------------------|---------------------------|------------------------|---------|---------------|
| AC1.1 | FR55, FR57 | Project Structure | 1.1 | Verify directory structure, config files exist |
| AC1.2 | FR55 | Dockerfiles, Containerization | 1.2 | Build images, verify ports, health checks |
| AC1.3 | FR42-FR45 | Database Setup, Alembic | 1.3 | Connect to databases, run migrations |
| AC1.4 | FR56, FR58, FR59 | Kubernetes Manifests | 1.4 | Apply manifests, verify pods, services |
| AC1.5 | FR59 | Service Discovery, ConfigMaps | 1.5 | Test DNS resolution, service communication |
| AC1.6 | FR55, FR56 | Deployment, Health Checks | All | End-to-end deployment test |
| AC1.7 | FR58 | ConfigMaps, Secrets | 1.4, 1.5 | Verify environment-specific configs |
| AC1.8 | FR42-FR45 | PersistentVolumes, StatefulSets | 1.3, 1.4 | Test data persistence across restarts |

## Risks, Assumptions, Open Questions

**Risks:**
1. **Risk:** Kubernetes cluster setup complexity may delay development
   - **Mitigation:** Use local Kubernetes (Docker Desktop, Minikube) for development, document setup process clearly
   - **Impact:** Medium - Could delay Epic 1 completion

2. **Risk:** Database connection issues between services and StatefulSets
   - **Mitigation:** Test database connectivity early, use init containers for migrations, implement retry logic
   - **Impact:** High - Blocks all subsequent epics

3. **Risk:** Docker image build failures due to dependency issues
   - **Mitigation:** Pin dependency versions, test builds in CI-like environment, document build process
   - **Impact:** Medium - Delays deployment testing

**Assumptions:**
1. **Assumption:** Developer has access to Kubernetes cluster (local or cloud)
   - **Validation:** Verify cluster access before starting Epic 1
   - **If False:** Provide setup instructions or use Docker Compose as fallback

2. **Assumption:** All required tools (Docker, kubectl, Python, Node.js) are installed
   - **Validation:** Check tool versions in Story 1.1
   - **If False:** Provide installation instructions

3. **Assumption:** Kubernetes cluster has sufficient resources (CPU, memory, storage)
   - **Validation:** Check cluster resources before deployment
   - **If False:** Adjust resource requests/limits or scale cluster

**Open Questions:**
1. **Question:** Should we use init containers for database migrations or run them manually?
   - **Decision Needed:** Recommend init containers for automated migrations
   - **Answer:** Use init containers for production, manual for development flexibility

2. **Question:** What storage class should be used for PersistentVolumes?
   - **Decision Needed:** Depends on cluster (local: hostPath, cloud: cloud provider storage)
   - **Answer:** Use default storage class, document cluster-specific requirements

3. **Question:** Should we implement network policies for service isolation?
   - **Decision Needed:** Optional for MVP, recommended for production
   - **Answer:** Defer to post-MVP, focus on basic connectivity for MVP

## Test Strategy Summary

**Unit Tests:**
- Not applicable for Epic 1 (infrastructure setup, no business logic)

**Integration Tests:**
- **Database Connectivity:** Test each service can connect to its database
- **Health Check Endpoints:** Verify `/health` endpoints return correct responses
- **Service Discovery:** Test services can resolve each other via Kubernetes DNS
- **Configuration Loading:** Verify ConfigMaps and Secrets are loaded correctly

**End-to-End Tests:**
- **Full Deployment:** Deploy all services to Kubernetes, verify all pods are running
- **Health Check Verification:** Test all health endpoints are accessible
- **Database Persistence:** Restart pods, verify database data persists
- **Service Communication:** Test services can communicate via service names

**Manual Testing:**
- **Build Verification:** Build all Docker images, verify no build errors
- **Deployment Verification:** Apply Kubernetes manifests, verify all resources created
- **Functionality Verification:** Test health endpoints, verify service discovery works
- **Documentation Verification:** Verify README files are complete and accurate

**Test Tools:**
- `kubectl` for Kubernetes resource verification
- `curl` or `httpie` for API endpoint testing
- `docker` for image build verification
- `psql` for database connectivity testing

**Test Coverage Goals:**
- 100% of infrastructure components deployed and verified
- All health check endpoints tested
- All service discovery mechanisms tested
- Database persistence verified

