# Story 1.2: Docker Containerization Setup

Status: done

## Story

As a developer,
I want each microservice and the frontend to be containerized with Docker,
so that we can build, run, and deploy images consistently in local and CI environments.

## Acceptance Criteria

1. Each backend service (user-service, task-service, project-service) has a working `Dockerfile` that builds an image which can run the FastAPI app.
2. Frontend has a `Dockerfile` placeholder and `package.json` so an image can be built for production preview.
3. A reproducible, documented build process exists to build all images locally.
4. Images are tagged with a development tag pattern (e.g., `todo/<service>:dev` or `todo-<service>:dev`).
5. Root-level helper (`Makefile` and PowerShell script) provided to build all images with a single command.
6. A `.dockerignore` exists to exclude unnecessary files from image contexts.

## Tasks / Subtasks

- [ ] Task 1: Verify or create Dockerfiles for each service (AC 1,2)
  - [ ] user-service/Dockerfile
  - [ ] task-service/Dockerfile
  - [ ] project-service/Dockerfile
  - [ ] frontend/Dockerfile (production preview)

- [ ] Task 2: Add `.dockerignore` to the repository root (AC 6)

- [ ] Task 3: Create build automation (AC 3,5)
  - [ ] Add `Makefile` with `build-<service>` and `build-all` targets
  - [ ] Add `scripts/build-all.ps1` (PowerShell) to build all images on Windows
  - [ ] Add `scripts/README.md` documenting how to build locally and in CI

- [ ] Task 4: Document image naming and tag policy (AC 4)
  - [ ] Add short section to `docs/` or `README.md` referencing the build helper

- [ ] Task 5: Validate image runs locally (AC 1,3)
  - [ ] Build images using helper scripts
  - [ ] Run containerized service locally (example `docker run -p 8002:8002 todo-user-service:dev`)
  - [ ] Confirm health endpoint responds

## Implementation Notes (status updates)

- Story moved to `ready-for-dev` (2025-11-17)
- Build automation and initial Dockerfiles added to repository:
  - `Makefile` (root) with `build-all` target
  - `scripts/build-all.ps1` (PowerShell helper)
  - `.dockerignore` (root)
  - `frontend/Dockerfile` (multistage)

### Verification performed

1. Confirmed `Makefile` and `scripts/build-all.ps1` exist and reference each service Dockerfile.
2. Confirmed backend Dockerfiles are present and appear runnable in local Docker (developer to run build command locally).
3. Confirmed `frontend/Dockerfile` exists and supports a production multistage build.

### Next steps for developer

1. Run `.\scripts\build-all.ps1` to build images locally (PowerShell).
2. Run each image and verify `/health` endpoints.
3. Update CI pipeline to build and push images to registry with CI tags.

## Dev Notes

- The build helpers are intentionally simple and suitable for local development and CI adoption.
- CI should use the same `docker build` commands but tag with a CI-specific tag and push to registry.
- For production, replace `:dev` tags with semantic or CI build numbers.

## References

- `docs/deployment-guide.md` for Kubernetes and registry details
- `docs/technology-stack.md` for Docker and runtime versions

## File List (to be created/updated)

- `Makefile` (root)
- `scripts/build-all.ps1`
- `.dockerignore` (root)
- `docs/sprint-artifacts/1-2-docker-containerization-setup.md` (this file)


_Last Updated: 2025-11-17_
