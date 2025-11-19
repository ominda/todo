Kubernetes manifests for local development and production.

This directory contains base manifests and examples used by Story 1-4 and Story 1-5.

Included manifests:

- `namespace.yaml` - namespace for the application
- `user-deployment.yaml` - Deployment + Service for user-service
- `task-deployment.yaml` - Deployment + Service for task-service
- `project-deployment.yaml` - Deployment + Service for project-service
- `frontend-deployment.yaml` - Deployment + Service for frontend
- `postgres-pvc.yaml` - PVC template for a Postgres instance (local dev)
- `configmap-example.yaml` - Example ConfigMap for non-sensitive config
- `secret-example.yaml` - Example Secret manifests (template only)
- `kustomization.yaml` - Kustomize base to apply all manifests

Quickstart (local):

1. Ensure a Kubernetes cluster is available (Docker Desktop, minikube, kind)
2. Apply all manifests:

```powershell
kubectl apply -k k8s/
```

3. For quick verification, port-forward a service (example):

```powershell
kubectl -n todo port-forward svc/user-service 8002:8002
Invoke-RestMethod http://localhost:8002/health
```

Notes:
- Secrets in `secret-example.yaml` are templates. For production use sealed-secrets or inject secrets from your CI/CD system.
- The `postgres-pvc.yaml` is a template; local clusters may require different storage class names.
