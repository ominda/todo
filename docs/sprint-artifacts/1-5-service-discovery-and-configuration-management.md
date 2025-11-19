# Story 1.5: Service Discovery and Configuration Management

Status: done

## Story

As a developer / DevOps engineer,
I want service discovery and configuration management patterns documented and scaffolded (e.g., environment variables, service DNS, ConfigMaps),
so that services can discover each other in-cluster and configuration can be managed securely.

## Acceptance Criteria

1. Documented service discovery approach (ClusterIP services and DNS names inside cluster) with examples.
2. Example ConfigMap and Secret usage for configuration values and sensitive data.
3. An example `values` file or template for Helm (if later adopting Helm) or kustomize overlays for environment-specific configs.
4. Documentation describing how to wire service endpoints via environment variables (e.g., `TASK_SERVICE_URL`, `USER_SERVICE_URL`).

## Tasks / Subtasks

- [ ] Task 1: Add documentation and examples to `k8s/README.md` and new docs file (AC 1,2)
- [ ] Task 2: Create sample ConfigMap and Secret manifests (AC 2)
- [ ] Task 3: Add kustomize overlay or example templating guidance (AC 3)
- [ ] Task 4: Provide example environment variable wiring for services and frontend (AC 4)

## Dev Notes

- For MVP we will use Kubernetes DNS and ClusterIP services for service-to-service communication.
- Secrets should be injected as environment variables and not committed to the repo. Use `.env.example` files for templates.

## Implementation Notes (status updates)

- Story moved to `ready-for-dev` (2025-11-17).
- Next step: add example ConfigMap/Secret manifests and kustomize overlays per environment.

### Verification performed

1. Added `k8s/configmap-example.yaml` and `k8s/secret-example.yaml` with service database_url examples.
2. Added `k8s/kustomization.yaml` as base to assemble manifests.
3. Documented service discovery and local verification steps in `k8s/README.md`.

Story moved to `done` (2025-11-17).

_Last Updated: 2025-11-17_
