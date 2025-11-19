# ToDo - Technology Stack

**Author:** Indu
**Date:** 2025-11-16
**Version:** 1.0

---

## Executive Summary

This document defines the complete technology stack for the ToDo application, including rationale for each choice, versions, and key dependencies.

**Core Stack:**
- **Backend:** Python 3.11+ with FastAPI
- **Frontend:** React 18+ with TypeScript
- **Database:** PostgreSQL 15+
- **Container:** Docker
- **Orchestration:** Kubernetes
- **API Communication:** REST with JSON

---

## 1. Backend Technology Stack

### 1.1 Language: Python 3.11+

**Version:** 3.11 (LTS through October 2027)

**Rationale:**
- Modern Python with performance improvements
- Strong ecosystem for web development
- Excellent for learning (readable, expressive syntax)
- Type hints support (mypy for static type checking)
- User preference aligned with project goals

**Installation:**
```bash
# macOS
brew install python@3.11

# Ubuntu/Debian
sudo apt-get install python3.11 python3.11-venv python3.11-dev

# Verify
python3.11 --version
```

### 1.2 Web Framework: FastAPI 0.104+

**Version:** 0.104 (stable, actively maintained)

**Rationale:**
- Modern Python web framework (2018+)
- Async/await support for performance
- Automatic OpenAPI/Swagger documentation
- Built-in request validation (Pydantic)
- Type hints throughout (full IDE support)
- Excellent for microservices
- Strong learning value (modern patterns)

**Key Features:**
- Request validation with Pydantic
- Automatic API documentation at `/docs`
- Async endpoints for high performance
- Dependency injection for clean code
- CORS middleware support

**Installation:**
```bash
pip install fastapi==0.104.1
pip install uvicorn==0.24.0  # ASGI server
pip install python-multipart==0.0.6  # Form data support
```

### 1.3 Database: PostgreSQL 15+

**Version:** 15 (released October 2023)

**Rationale:**
- Most popular open-source relational database
- Excellent JSON support
- Strong consistency guarantees (ACID)
- Powerful query language (SQL)
- Perfect for microservices (per-service databases)
- Mature ecosystem with great tools

**Key Features:**
- JSONB data type
- Full-text search
- Window functions
- CTEs (Common Table Expressions)
- Foreign key constraints

**Installation (Docker):**
```bash
docker pull postgres:15-alpine
```

### 1.4 ORM: SQLAlchemy 2.0+

**Version:** 2.0 (released January 2023)

**Rationale:**
- De facto standard Python ORM
- Modern async support
- Excellent query building
- Type-safe with Pydantic
- Great documentation and community

**Installation:**
```bash
pip install sqlalchemy==2.0.23
pip install psycopg[binary]==3.9.10  # PostgreSQL driver
```

### 1.5 Database Migrations: Alembic 1.12+

**Version:** 1.12 (actively maintained)

**Rationale:**
- Standard tool for SQL migrations
- Version control for database schema
- Automatic migration generation
- Supports complex migrations
- Works seamlessly with SQLAlchemy

**Installation:**
```bash
pip install alembic==1.12.1
```

### 1.6 Authentication: PyJWT 2.8+

**Version:** 2.8 (stable, widely used)

**Rationale:**
- JWT token handling
- Industry standard for stateless auth
- Simple and secure
- Works with FastAPI middleware

**Installation:**
```bash
pip install PyJWT==2.8.1
pip install python-jose==3.3.0  # Alternative/complementary
```

### 1.7 Password Hashing: Bcrypt 4.0+

**Version:** 4.0 (stable, industry standard)

**Rationale:**
- Industry standard for password hashing
- Automatic salt generation
- Configurable work factor (security vs speed)
- Battle-tested security algorithm

**Installation:**
```bash
pip install bcrypt==4.1.0
```

### 1.8 Data Validation: Pydantic 2.0+

**Version:** 2.0 (released August 2023, bundled with FastAPI)

**Rationale:**
- Built-in to FastAPI
- Powerful data validation
- JSON schema generation
- Type hints and IDE support
- Easy to use decorators

**Features:**
- Request body validation
- Response schema validation
- Field validators
- Type coercion

### 1.9 Testing: pytest 7.4+

**Version:** 7.4 (stable, widely used)

**Rationale:**
- Industry standard testing framework
- Simple and powerful
- Great fixtures and plugins
- Excellent documentation
- Works with async code

**Installation:**
```bash
pip install pytest==7.4.3
pip install pytest-asyncio==0.21.1  # For async tests
pip install pytest-cov==4.1.0  # Coverage reports
```

### 1.10 Environment Configuration: python-dotenv 1.0+

**Version:** 1.0 (stable, widely used)

**Rationale:**
- Load environment variables from .env files
- Keeps secrets out of code
- Works with Kubernetes secrets

**Installation:**
```bash
pip install python-dotenv==1.0.0
```

### 1.11 HTTP Client: httpx 0.25+

**Version:** 0.25 (modern, async support)

**Rationale:**
- Modern HTTP client library
- Async/await support
- Compatible with asyncio
- Used for service-to-service communication

**Installation:**
```bash
pip install httpx==0.25.1
```

### 1.12 Logging: Python logging (stdlib)

**Rationale:**
- Built-in to Python
- Standard logging patterns
- Works with Kubernetes log collection
- Simple configuration

---

## 2. Frontend Technology Stack

### 2.1 Runtime: Node.js 18 LTS

**Version:** 18.18.0+ or 20 LTS (October 2023+)

**Rationale:**
- LTS version ensures stability
- Good performance for build tools
- Great npm ecosystem
- Long support window

**Installation:**
```bash
# Using nvm (recommended)
nvm install 20
nvm use 20

# Verify
node --version
npm --version
```

### 2.2 Framework: React 18+

**Version:** 18.2 (released March 2023)

**Rationale:**
- Industry leading UI library
- Virtual DOM for performance
- Strong ecosystem
- Excellent learning value
- Great developer experience

**Key Features:**
- Hooks for state management
- Functional components
- Component composition
- Hot module replacement (development)

**Installation:**
```bash
npm install react@18.2.0 react-dom@18.2.0
```

### 2.3 Language: TypeScript 5.0+

**Version:** 5.2 (released August 2023)

**Rationale:**
- Static typing for JavaScript
- Catches errors at compile time
- Excellent IDE support
- Modern language features
- Better for larger applications
- Learning value (type systems)

**Installation:**
```bash
npm install --save-dev typescript@5.2.2
```

### 2.4 Router: React Router v6+

**Version:** 6.16 (latest stable)

**Rationale:**
- Standard routing library for React
- Client-side navigation
- Component-based routing
- Query parameter support
- Deep linking support

**Installation:**
```bash
npm install react-router-dom@6.16.0
```

### 2.5 Styling: Tailwind CSS 3.3+

**Version:** 3.3 (released July 2023)

**Rationale:**
- Utility-first CSS framework
- Great for rapid development
- Customizable design system
- Works perfectly with shadcn/ui
- Modern approach to styling
- Smaller bundle size than alternatives

**Installation:**
```bash
npm install -D tailwindcss@3.3.5 postcss@8.4.31 autoprefixer@10.4.16
npx tailwindcss init -p
```

### 2.6 Component Library: shadcn/ui 0.7+

**Version:** 0.7 (regularly updated, built on Radix UI)

**Rationale:**
- Modern, accessible components
- Built on Radix UI primitives
- Fully customizable with Tailwind
- Copy-paste component model (not npm package)
- Excellent for learning component patterns
- WCAG 2.1 AA accessibility built-in

**Components Used:**
- Button, Input, Select, Dialog, Toast, Badge
- Avatar, Separator, DropdownMenu
- Form elements and dialogs

**Installation:**
```bash
npm install -D shadcn-ui
# Add components as needed
```

### 2.7 Form Management: React Hook Form 7.47+

**Version:** 7.47 (stable, performant)

**Rationale:**
- Lightweight form validation
- Minimal re-renders
- Works great with TypeScript
- Easy validation integration
- Good integration with React

**Installation:**
```bash
npm install react-hook-form@7.47.0
npm install zod@3.22.4  # Optional schema validation
```

### 2.8 HTTP Client: Axios 1.5+

**Version:** 1.5 (stable, widely used)

**Rationale:**
- Promise-based HTTP client
- Request/response interceptors
- Easy to configure
- Great error handling
- Works with async/await

**Installation:**
```bash
npm install axios@1.5.0
```

### 2.9 State Management: React Context API (built-in) + Optional Redux

**Approach:** Start with Context API, add Redux if needed

**Rationale:**
- Context API built into React (no external dependency for MVP)
- Sufficient for MVP scope
- Can upgrade to Redux for more complex state (post-MVP)

**Installation (if adding Redux):**
```bash
npm install @reduxjs/toolkit react-redux
```

### 2.10 Build Tool: Vite 4.4+

**Version:** 4.4 (released August 2023)

**Rationale:**
- Lightning-fast build tool
- Native ES modules support
- Excellent development experience (hot reload)
- Much faster than Create React App
- Great for learning modern web development

**Installation:**
```bash
npm create vite@latest my-app -- --template react-ts
npm install
npm run dev
```

### 2.11 Testing: Vitest 0.34+ (or Jest 29+)

**Version:** 0.34 (modern, fast)

**Rationale:**
- Lightning-fast test runner
- Jest-compatible API (easy migration)
- Great for React/TypeScript projects
- Works with Vite

**Installation:**
```bash
npm install -D vitest@0.34.6
npm install -D @testing-library/react@14.0.0
npm install -D @testing-library/jest-dom@6.1.4
```

### 2.12 Linting: ESLint 8.48+

**Version:** 8.48 (actively maintained)

**Rationale:**
- Code quality and consistency
- Catches common errors
- Works with TypeScript

**Installation:**
```bash
npm install --save-dev eslint@8.48.0
npm install --save-dev @typescript-eslint/eslint-plugin@6.7.0
npm install --save-dev @typescript-eslint/parser@6.7.0
```

### 2.13 Formatting: Prettier 3.0+

**Version:** 3.0 (released July 2023)

**Rationale:**
- Automatic code formatting
- Consistent code style
- Reduces bike-shedding
- Easy integration with IDE

**Installation:**
```bash
npm install --save-dev prettier@3.0.3
```

---

## 3. Container and Orchestration

### 3.1 Container Runtime: Docker 24+

**Version:** 24+ (latest stable)

**Rationale:**
- Industry standard containerization
- Reproducible builds
- Easy deployment
- Works with Kubernetes

**Installation:**
```bash
# macOS: Use Docker Desktop
https://www.docker.com/products/docker-desktop

# Ubuntu/Debian
curl -fsSL https://get.docker.com -o get-docker.sh | sh
```

### 3.2 Kubernetes 1.27+

**Version:** 1.27+ (released April 2023)

**Rationale:**
- Industry standard container orchestration
- Learning objective
- Great for microservices
- Mature and stable

**Local Options:**
- Docker Desktop (built-in Kubernetes)
- Minikube v1.30+
- Kind (Kubernetes in Docker) v0.20+

**Installation:**
```bash
# Docker Desktop: Enable Kubernetes in settings

# Or Minikube:
brew install minikube
minikube start

# Or Kind:
brew install kind
kind create cluster
```

### 3.3 Container Registry

**For Development:**
- Docker Hub (free, rate limited)
- Local Docker images (no push needed)

**For Production:**
- Azure Container Registry (ACR)
- AWS ECR
- Google Container Registry (GCR)
- DockerHub (paid)

---

## 4. Development Tools

### 4.1 Version Control: Git

**Rationale:**
- Industry standard version control
- Essential for any project

### 4.2 IDE: Visual Studio Code

**Rationale:**
- Best-in-class code editor
- Excellent Python and JavaScript support
- Great extensions ecosystem

**Essential Extensions:**
- Python (Microsoft)
- Pylance
- ESLint
- Prettier
- Thunder Client / REST Client (API testing)
- Docker

### 4.3 API Testing: Postman / Thunder Client

**Rationale:**
- Test APIs without code
- Save requests for documentation
- Easy collaboration

### 4.4 Database Tools

**pgAdmin** (Web-based PostgreSQL management)
```bash
docker run -p 5050:80 dpage/pgadmin4
```

**DBeaver** (Desktop tool)
https://dbeaver.io/

---

## 5. Project Dependencies Summary

### 5.1 Backend (Task Service Example)

**File:** `task-service/requirements.txt`

```
# Web Framework
fastapi==0.104.1
uvicorn==0.24.0
python-multipart==0.0.6

# Database
sqlalchemy==2.0.23
psycopg[binary]==3.9.10
alembic==1.12.1

# Authentication
pyjwt==2.8.1
bcrypt==4.1.0

# Data Validation
pydantic==2.4.2

# Environment
python-dotenv==1.0.0

# HTTP Client (service-to-service)
httpx==0.25.1

# Development
pytest==7.4.3
pytest-asyncio==0.21.1
pytest-cov==4.1.0
black==23.10.1
flake8==6.1.0
mypy==1.6.0

# Logging
python-json-logger==2.0.7  # Optional for structured logging
```

### 5.2 Frontend

**File:** `frontend/package.json`

```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.16.0",
    "axios": "^1.5.0",
    "react-hook-form": "^7.47.0",
    "zod": "^3.22.4",
    "@hookform/resolvers": "^3.3.2"
  },
  "devDependencies": {
    "typescript": "^5.2.2",
    "vite": "^4.4.9",
    "@vitejs/plugin-react": "^4.0.3",
    "tailwindcss": "^3.3.5",
    "postcss": "^8.4.31",
    "autoprefixer": "^10.4.16",
    "eslint": "^8.48.0",
    "@typescript-eslint/eslint-plugin": "^6.7.0",
    "@typescript-eslint/parser": "^6.7.0",
    "prettier": "^3.0.3",
    "vitest": "^0.34.6",
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^6.1.4",
    "shadcn-ui": "^0.0.4"
  }
}
```

---

## 6. Development Environment Setup

### 6.1 Project Structure

```
todo/
├── user-service/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routes/
│   │   └── database.py
│   ├── alembic/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── task-service/
│   ├── app/
│   ├── alembic/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── project-service/
│   ├── app/
│   ├── alembic/
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── App.tsx
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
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
    └── technology-stack.md (this file)
```

### 6.2 Environment Setup Script

**File:** `setup-dev-env.sh`

```bash
#!/bin/bash

# Setup Python virtual environments
for service in user-service task-service project-service; do
  echo "Setting up $service..."
  cd "$service"
  python3.11 -m venv venv
  source venv/bin/activate
  pip install --upgrade pip
  pip install -r requirements.txt
  cd ..
done

# Setup frontend
echo "Setting up frontend..."
cd frontend
nvm use 20
npm install
cd ..

echo "Development environment setup complete!"
echo "To activate a service environment: source service-name/venv/bin/activate"
echo "To start frontend: cd frontend && npm run dev"
```

---

## 7. Version Compatibility Matrix

| Component | Version | Status | EOL |
|-----------|---------|--------|-----|
| Python | 3.11 | LTS | Oct 2027 |
| FastAPI | 0.104 | Stable | N/A |
| PostgreSQL | 15 | LTS | Oct 2027 |
| React | 18 | LTS-like | N/A |
| Node.js | 20 | LTS | Apr 2026 |
| Docker | 24 | Latest | N/A |
| Kubernetes | 1.27+ | Latest | ~4 months |

---

## 8. Performance Characteristics

**Build Time:**
- Backend services: 2-3 seconds (Vite-like)
- Frontend: 1-2 seconds (Vite)
- Full Docker build: 30-60 seconds per image

**Runtime Performance:**
- API response: < 500ms (target)
- Database query: < 100ms (target)
- Frontend load: < 3 seconds (target)

**Bundle Size:**
- Frontend JS: ~50-100KB (gzipped)
- Backend image: ~150-200MB

---

## 9. Security Considerations

**Dependencies:**
- Regular security updates via Dependabot
- Use specific versions (not wildcards)
- Review security advisories

**Best Practices:**
- Keep all packages up to date
- Use secrets for sensitive data
- Enable CORS appropriately
- Validate all inputs
- Use HTTPS in production

---

## 10. Learning Value

**Technologies Chosen for Learning:**

| Technology | Learning Value |
|------------|----------------|
| FastAPI | Modern Python web framework, async patterns |
| SQLAlchemy | ORM best practices, database patterns |
| React + TypeScript | Frontend frameworks, type systems |
| Kubernetes | Container orchestration, DevOps |
| Docker | Containerization, reproducible builds |
| PostgreSQL | Relational databases, SQL |
| Microservices | Distributed system patterns |

---

## 11. Future Considerations

### 11.1 Potential Upgrades

**GraphQL:**
- Consider adding GraphQL alongside REST
- Libraries: Strawberry GraphQL, Graphene

**WebSockets:**
- Real-time updates for task changes
- Libraries: WebSocket in FastAPI, Socket.IO

**Caching:**
- Redis for session/cache
- Libraries: redis-py, aioredis

**Background Jobs:**
- Async task processing
- Libraries: Celery, Dramatiq, Rq

### 11.2 Performance Optimization

- Database connection pooling
- Query optimization and indexing
- Frontend code splitting
- Image optimization
- CDN for static assets

---

## References

**Documentation:**
- Python: https://python.org/
- FastAPI: https://fastapi.tiangolo.com/
- React: https://react.dev/
- TypeScript: https://www.typescriptlang.org/
- PostgreSQL: https://www.postgresql.org/
- Docker: https://www.docker.com/
- Kubernetes: https://kubernetes.io/

**Community Resources:**
- Python Packaging: https://packaging.python.org/
- npm: https://www.npmjs.com/
- Docker Hub: https://hub.docker.com/
- Kubernetes Ecosystem: https://landscape.cncf.io/

---

_This technology stack document provides complete details on tool versions and rationale._

_Keep this document updated as versions are upgraded throughout the project lifecycle._
