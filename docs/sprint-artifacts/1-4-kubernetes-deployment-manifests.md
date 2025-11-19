# Story 1.4: Kubernetes Deployment Manifests

Status: done

## Story

As a developer / DevOps engineer,
I want Kubernetes manifests for each service and the necessary infra (namespace, ConfigMaps, Secrets, PersistentVolumeClaims for DBs),
so that the application can be deployed to local or cloud Kubernetes clusters using a repeatable set of manifests.

## Acceptance Criteria

1. A `k8s/` directory contains namespaced manifests for:
   - Namespace and common labels
   - Deployments and Services for `user-service`, `task-service`, and `project-service`
   - Ingress (or ingress placeholder) for frontend routing
   - PersistentVolumeClaim templates for PostgreSQL (or notes for PV provisioning)
   - ConfigMap examples and Secret manifests (templated)
2. Resource requests/limits and health probes are defined in the service deployments.
3. A documented `kubectl apply -f k8s/` workflow is present in `k8s/README.md`.
4. A local dev option is documented (port-forwarding commands, `kubectl port-forward`) for quick verification.

## Tasks / Subtasks

- [ ] Task 1: Add namespace manifest (AC 1)
- [ ] Task 2: Add Deployment and Service manifests for each backend and frontend (AC 1)
- [ ] Task 3: Add PVC templates and notes for local dev (AC 1)
- [ ] Task 4: Add health/readiness probes and resource limits to deployments (AC 2)
- [ ] Task 5: Document apply and verification workflow in `k8s/README.md` (AC 3,4)

## Dev Notes

- For local dev we recommend using `Docker Desktop`, `minikube`, or `kind` and `kubectl` set to the chosen context.
- Secrets should be created with `kubectl create secret generic` or via sealed-secrets in production.

## Implementation Notes (status updates)

- Story moved to `ready-for-dev` (2025-11-17).
- `k8s/namespace.yaml` and `k8s/README.md` already exist as initial artifacts; next step is adding service manifests per story 1-4 subtasks.

### Verification performed

1. Created Deployment + Service manifests for `user-service`, `task-service`, `project-service`, and `frontend` in `k8s/`.
2. Added PVC template (`postgres-pvc.yaml`) and `kustomization.yaml` to apply the base manifests.
3. Added readiness/liveness probes and resource requests/limits in each Deployment.

Story moved to `done` (2025-11-17).

_Last Updated: 2025-11-17_
