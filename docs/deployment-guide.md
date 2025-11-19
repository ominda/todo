# ToDo - Deployment Guide

**Author:** Indu
**Date:** 2025-11-16
**Version:** 1.0

---

## Executive Summary

This guide provides complete instructions for deploying the ToDo application to Kubernetes. It includes:
- Prerequisites and setup
- Building Docker images
- Kubernetes manifests for all services
- Configuration management (ConfigMaps and Secrets)
- Deployment procedures
- Verification and troubleshooting

---

## Prerequisites

### Required Tools

```bash
# Kubernetes (local)
- Docker Desktop with Kubernetes enabled, OR
- Minikube v1.30+, OR
- Kind v0.20+

# Command-line tools
- kubectl v1.27+ (Kubernetes CLI)
- docker v20.10+ (Docker CLI)
- helm v3.12+ (Package manager, optional)

# Access
- Docker Registry (Docker Hub, ECR, or private registry)
- Kubernetes cluster API access
```

### System Requirements

- **CPU:** Minimum 4 cores (development), 8+ cores (production)
- **Memory:** Minimum 8GB (development), 16GB+ (production)
- **Disk:** Minimum 50GB (includes databases)
- **Network:** Network connectivity between services

### Check Prerequisites

```bash
# Check Docker
docker --version
docker run hello-world

# Check Kubernetes
kubectl version --client
kubectl cluster-info

# Verify cluster is running
kubectl get nodes
```

---

## 1. Building Docker Images

### 1.1 Build Backend Services

Each service has a Dockerfile. Build them from their respective directories.

**Task Service:**
```bash
cd task-service
docker build -t todo-task-service:latest .
docker tag todo-task-service:latest todo-task-service:v1.0.0
```

**User Service:**
```bash
cd user-service
docker build -t todo-user-service:latest .
docker tag todo-user-service:latest todo-user-service:v1.0.0
```

**Project Service:**
```bash
cd project-service
docker build -t todo-project-service:latest .
docker tag todo-project-service:latest todo-project-service:v1.0.0
```

### 1.2 Build Frontend

```bash
cd frontend
docker build -t todo-frontend:latest .
docker tag todo-frontend:latest todo-frontend:v1.0.0
```

### 1.3 Push to Registry

For local development (Docker Desktop):
```bash
# Images automatically available in Docker Desktop Kubernetes
```

For production or remote registry:
```bash
# Tag with registry
docker tag todo-task-service:v1.0.0 myregistry.azurecr.io/todo-task-service:v1.0.0

# Push to registry
docker push myregistry.azurecr.io/todo-task-service:v1.0.0
docker push myregistry.azurecr.io/todo-user-service:v1.0.0
docker push myregistry.azurecr.io/todo-project-service:v1.0.0
docker push myregistry.azurecr.io/todo-frontend:v1.0.0
```

---

## 2. Kubernetes Namespace Setup

Create a Kubernetes namespace for the ToDo application.

**File:** `k8s/00-namespace.yaml`

```yaml
---
apiVersion: v1
kind: Namespace
metadata:
  name: todo
  labels:
    app: todo
    environment: development
```

**Apply:**
```bash
kubectl apply -f k8s/00-namespace.yaml
```

**Verify:**
```bash
kubectl get namespaces
kubectl get all -n todo
```

---

## 3. Configuration Management

### 3.1 ConfigMaps

Store non-sensitive configuration data.

**File:** `k8s/01-configmaps.yaml`

```yaml
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: todo-config
  namespace: todo
  labels:
    app: todo
data:
  LOG_LEVEL: "INFO"
  ENVIRONMENT: "development"
  DATABASE_POOL_SIZE: "10"
  DATABASE_MAX_OVERFLOW: "20"

---
apiVersion: v1
kind: ConfigMap
metadata:
  name: todo-services-config
  namespace: todo
  labels:
    app: todo
data:
  USER_SERVICE_URL: "http://user-service:8002"
  TASK_SERVICE_URL: "http://task-service:8001"
  PROJECT_SERVICE_URL: "http://project-service:8003"
  SERVICE_TIMEOUT: "5"
  SERVICE_RETRIES: "3"
```

**Apply:**
```bash
kubectl apply -f k8s/01-configmaps.yaml
```

### 3.2 Secrets

Store sensitive configuration (passwords, API keys).

**Create Secrets (with actual values):**
```bash
# Create User Service Database Secret
kubectl create secret generic user-db-secret \
  --from-literal=username=user_db_user \
  --from-literal=password=secure_password_123 \
  --from-literal=database=users_db \
  -n todo

# Create Task Service Database Secret
kubectl create secret generic task-db-secret \
  --from-literal=username=task_db_user \
  --from-literal=password=secure_password_456 \
  --from-literal=database=tasks_db \
  -n todo

# Create Project Service Database Secret
kubectl create secret generic project-db-secret \
  --from-literal=username=project_db_user \
  --from-literal=password=secure_password_789 \
  --from-literal=database=projects_db \
  -n todo

# Create JWT Secret
kubectl create secret generic jwt-secret \
  --from-literal=secret_key=your_jwt_secret_key_change_in_production \
  -n todo
```

**Or via YAML file:** `k8s/02-secrets.yaml`

```yaml
---
apiVersion: v1
kind: Secret
metadata:
  name: user-db-secret
  namespace: todo
type: Opaque
stringData:
  username: user_db_user
  password: secure_password_123
  database: users_db

---
apiVersion: v1
kind: Secret
metadata:
  name: task-db-secret
  namespace: todo
type: Opaque
stringData:
  username: task_db_user
  password: secure_password_456
  database: tasks_db

---
apiVersion: v1
kind: Secret
metadata:
  name: project-db-secret
  namespace: todo
type: Opaque
stringData:
  username: project_db_user
  password: secure_password_789
  database: projects_db

---
apiVersion: v1
kind: Secret
metadata:
  name: jwt-secret
  namespace: todo
type: Opaque
stringData:
  secret_key: "your_jwt_secret_key_change_in_production"
```

**Apply:**
```bash
kubectl apply -f k8s/02-secrets.yaml
```

**Verify:**
```bash
kubectl get secrets -n todo
kubectl describe secret jwt-secret -n todo
```

---

## 4. PostgreSQL Databases

Deploy PostgreSQL instances for each service.

**File:** `k8s/03-databases.yaml`

```yaml
---
# User Service Database
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: user-db-pvc
  namespace: todo
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: standard

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: user-db
  namespace: todo
  labels:
    app: todo
    service: user-db
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: user-db
  template:
    metadata:
      labels:
        app: todo
        service: user-db
    spec:
      containers:
      - name: postgres
        image: postgres:15-alpine
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: user-db-secret
              key: username
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: user-db-secret
              key: password
        - name: POSTGRES_DB
          valueFrom:
            secretKeyRef:
              name: user-db-secret
              key: database
        volumeMounts:
        - name: postgres-storage
          mountPath: /var/lib/postgresql/data
          subPath: user-db
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 5
          periodSeconds: 10
      volumes:
      - name: postgres-storage
        persistentVolumeClaim:
          claimName: user-db-pvc

---
apiVersion: v1
kind: Service
metadata:
  name: user-db
  namespace: todo
  labels:
    app: todo
    service: user-db
spec:
  ports:
  - port: 5432
    targetPort: 5432
    protocol: TCP
  selector:
    app: todo
    service: user-db
  type: ClusterIP

---
# Task Service Database
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: task-db-pvc
  namespace: todo
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: standard

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: task-db
  namespace: todo
  labels:
    app: todo
    service: task-db
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: task-db
  template:
    metadata:
      labels:
        app: todo
        service: task-db
    spec:
      containers:
      - name: postgres
        image: postgres:15-alpine
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: task-db-secret
              key: username
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: task-db-secret
              key: password
        - name: POSTGRES_DB
          valueFrom:
            secretKeyRef:
              name: task-db-secret
              key: database
        volumeMounts:
        - name: postgres-storage
          mountPath: /var/lib/postgresql/data
          subPath: task-db
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 5
          periodSeconds: 10
      volumes:
      - name: postgres-storage
        persistentVolumeClaim:
          claimName: task-db-pvc

---
apiVersion: v1
kind: Service
metadata:
  name: task-db
  namespace: todo
  labels:
    app: todo
    service: task-db
spec:
  ports:
  - port: 5432
    targetPort: 5432
    protocol: TCP
  selector:
    app: todo
    service: task-db
  type: ClusterIP

---
# Project Service Database
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: project-db-pvc
  namespace: todo
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
  storageClassName: standard

---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: project-db
  namespace: todo
  labels:
    app: todo
    service: project-db
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: project-db
  template:
    metadata:
      labels:
        app: todo
        service: project-db
    spec:
      containers:
      - name: postgres
        image: postgres:15-alpine
        ports:
        - containerPort: 5432
        env:
        - name: POSTGRES_USER
          valueFrom:
            secretKeyRef:
              name: project-db-secret
              key: username
        - name: POSTGRES_PASSWORD
          valueFrom:
            secretKeyRef:
              name: project-db-secret
              key: password
        - name: POSTGRES_DB
          valueFrom:
            secretKeyRef:
              name: project-db-secret
              key: database
        volumeMounts:
        - name: postgres-storage
          mountPath: /var/lib/postgresql/data
          subPath: project-db
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          exec:
            command:
            - /bin/sh
            - -c
            - pg_isready -U $POSTGRES_USER
          initialDelaySeconds: 5
          periodSeconds: 10
      volumes:
      - name: postgres-storage
        persistentVolumeClaim:
          claimName: project-db-pvc

---
apiVersion: v1
kind: Service
metadata:
  name: project-db
  namespace: todo
  labels:
    app: todo
    service: project-db
spec:
  ports:
  - port: 5432
    targetPort: 5432
    protocol: TCP
  selector:
    app: todo
    service: project-db
  type: ClusterIP
```

**Apply:**
```bash
kubectl apply -f k8s/03-databases.yaml
kubectl wait --for=condition=ready pod -l service=user-db -n todo --timeout=300s
kubectl wait --for=condition=ready pod -l service=task-db -n todo --timeout=300s
kubectl wait --for=condition=ready pod -l service=project-db -n todo --timeout=300s
```

**Verify:**
```bash
kubectl get pods -n todo -l service=user-db
kubectl get services -n todo | grep db
```

---

## 5. Microservices Deployments

### 5.1 User Service

**File:** `k8s/04-user-service.yaml`

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: user-service
  namespace: todo
  labels:
    app: todo
    service: user-service
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: user-service
  template:
    metadata:
      labels:
        app: todo
        service: user-service
    spec:
      containers:
      - name: user-service
        image: todo-user-service:v1.0.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8002
          name: http
        env:
        - name: DATABASE_URL
          value: "postgresql://user_db_user:secure_password_123@user-db:5432/users_db"
        - name: JWT_SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: jwt-secret
              key: secret_key
        - name: LOG_LEVEL
          valueFrom:
            configMapKeyRef:
              name: todo-config
              key: LOG_LEVEL
        - name: ENVIRONMENT
          valueFrom:
            configMapKeyRef:
              name: todo-config
              key: ENVIRONMENT
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8002
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8002
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: user-service
  namespace: todo
  labels:
    app: todo
    service: user-service
spec:
  ports:
  - port: 8002
    targetPort: 8002
    protocol: TCP
    name: http
  selector:
    app: todo
    service: user-service
  type: ClusterIP
```

**Apply:**
```bash
kubectl apply -f k8s/04-user-service.yaml
kubectl wait --for=condition=ready pod -l service=user-service -n todo --timeout=300s
```

### 5.2 Task Service

**File:** `k8s/05-task-service.yaml`

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: task-service
  namespace: todo
  labels:
    app: todo
    service: task-service
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: task-service
  template:
    metadata:
      labels:
        app: todo
        service: task-service
    spec:
      containers:
      - name: task-service
        image: todo-task-service:v1.0.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8001
          name: http
        env:
        - name: DATABASE_URL
          value: "postgresql://task_db_user:secure_password_456@task-db:5432/tasks_db"
        - name: USER_SERVICE_URL
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: USER_SERVICE_URL
        - name: PROJECT_SERVICE_URL
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: PROJECT_SERVICE_URL
        - name: SERVICE_TIMEOUT
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: SERVICE_TIMEOUT
        - name: LOG_LEVEL
          valueFrom:
            configMapKeyRef:
              name: todo-config
              key: LOG_LEVEL
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: task-service
  namespace: todo
  labels:
    app: todo
    service: task-service
spec:
  ports:
  - port: 8001
    targetPort: 8001
    protocol: TCP
    name: http
  selector:
    app: todo
    service: task-service
  type: ClusterIP
```

**Apply:**
```bash
kubectl apply -f k8s/05-task-service.yaml
kubectl wait --for=condition=ready pod -l service=task-service -n todo --timeout=300s
```

### 5.3 Project Service

**File:** `k8s/06-project-service.yaml`

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: project-service
  namespace: todo
  labels:
    app: todo
    service: project-service
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: project-service
  template:
    metadata:
      labels:
        app: todo
        service: project-service
    spec:
      containers:
      - name: project-service
        image: todo-project-service:v1.0.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 8003
          name: http
        env:
        - name: DATABASE_URL
          value: "postgresql://project_db_user:secure_password_789@project-db:5432/projects_db"
        - name: USER_SERVICE_URL
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: USER_SERVICE_URL
        - name: TASK_SERVICE_URL
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: TASK_SERVICE_URL
        - name: SERVICE_TIMEOUT
          valueFrom:
            configMapKeyRef:
              name: todo-services-config
              key: SERVICE_TIMEOUT
        - name: LOG_LEVEL
          valueFrom:
            configMapKeyRef:
              name: todo-config
              key: LOG_LEVEL
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8003
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8003
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: project-service
  namespace: todo
  labels:
    app: todo
    service: project-service
spec:
  ports:
  - port: 8003
    targetPort: 8003
    protocol: TCP
    name: http
  selector:
    app: todo
    service: project-service
  type: ClusterIP
```

**Apply:**
```bash
kubectl apply -f k8s/06-project-service.yaml
kubectl wait --for=condition=ready pod -l service=project-service -n todo --timeout=300s
```

---

## 6. Frontend Deployment

**File:** `k8s/07-frontend.yaml`

```yaml
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: frontend
  namespace: todo
  labels:
    app: todo
    service: frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: todo
      service: frontend
  template:
    metadata:
      labels:
        app: todo
        service: frontend
    spec:
      containers:
      - name: frontend
        image: todo-frontend:v1.0.0
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 80
          name: http
        env:
        - name: REACT_APP_API_URL
          value: "http://localhost:8001"
        - name: REACT_APP_USER_SERVICE_URL
          value: "http://localhost:8002"
        - name: REACT_APP_PROJECT_SERVICE_URL
          value: "http://localhost:8003"
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "250m"
        livenessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 15
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /
            port: 80
          initialDelaySeconds: 5
          periodSeconds: 5

---
apiVersion: v1
kind: Service
metadata:
  name: frontend
  namespace: todo
  labels:
    app: todo
    service: frontend
spec:
  ports:
  - port: 80
    targetPort: 80
    protocol: TCP
    name: http
  selector:
    app: todo
    service: frontend
  type: LoadBalancer
```

**Apply:**
```bash
kubectl apply -f k8s/07-frontend.yaml
kubectl wait --for=condition=ready pod -l service=frontend -n todo --timeout=300s
```

---

## 7. Complete Deployment

Deploy all components in order:

```bash
# Create namespace
kubectl apply -f k8s/00-namespace.yaml

# Create ConfigMaps and Secrets
kubectl apply -f k8s/01-configmaps.yaml
kubectl apply -f k8s/02-secrets.yaml

# Deploy databases (wait for ready)
kubectl apply -f k8s/03-databases.yaml
kubectl wait --for=condition=ready pod -l service=user-db -n todo --timeout=300s
kubectl wait --for=condition=ready pod -l service=task-db -n todo --timeout=300s
kubectl wait --for=condition=ready pod -l service=project-db -n todo --timeout=300s

# Deploy services (wait for ready)
kubectl apply -f k8s/04-user-service.yaml
kubectl apply -f k8s/05-task-service.yaml
kubectl apply -f k8s/06-project-service.yaml
kubectl apply -f k8s/07-frontend.yaml

# Wait for all services ready
kubectl wait --for=condition=ready pod -l app=todo -n todo --timeout=300s
```

---

## 8. Verification and Testing

### 8.1 Verify Deployment

```bash
# Check all resources are running
kubectl get all -n todo

# Check pods status
kubectl get pods -n todo

# Check services
kubectl get services -n todo

# Check endpoints
kubectl get endpoints -n todo
```

### 8.2 View Logs

```bash
# User service logs
kubectl logs -n todo -l service=user-service

# Task service logs
kubectl logs -n todo -l service=task-service

# Follow logs in real-time
kubectl logs -f -n todo -l service=user-service
```

### 8.3 Test Services

**Port Forward for Local Testing:**
```bash
# Forward task service to localhost
kubectl port-forward -n todo svc/task-service 8001:8001

# Forward user service to localhost
kubectl port-forward -n todo svc/user-service 8002:8002

# Forward project service to localhost
kubectl port-forward -n todo svc/project-service 8003:8003

# Forward frontend to localhost
kubectl port-forward -n todo svc/frontend 3000:80
```

**Test User Registration:**
```bash
curl -X POST http://localhost:8002/api/v1/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123!",
    "name": "Test User"
  }'
```

**Test Task Creation:**
```bash
# First, get JWT token via login, then:
curl -X POST http://localhost:8001/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {jwt_token}" \
  -d '{
    "title": "Test Task",
    "status": "Not Started",
    "priority": "Medium"
  }'
```

### 8.4 Check Service Discovery

```bash
# From within a pod, services are accessible by DNS name
kubectl run -it --rm debug --image=ubuntu:latest --restart=Never -n todo -- bash

# Inside the pod:
apt-get update && apt-get install -y curl
curl http://user-service:8002/health
curl http://task-service:8001/health
curl http://project-service:8003/health
```

---

## 9. Troubleshooting

### 9.1 Pods Not Starting

```bash
# Check pod status
kubectl describe pod <pod-name> -n todo

# Check events
kubectl get events -n todo

# Check logs
kubectl logs <pod-name> -n todo
```

### 9.2 Database Connection Issues

```bash
# Test database connectivity
kubectl run -it --rm postgres-client --image=postgres:15 --restart=Never -n todo -- bash

# Inside the pod, test connection:
psql -h user-db -U user_db_user -d users_db -c "SELECT 1;"
```

### 9.3 Service Communication Issues

```bash
# Check if services can communicate
kubectl exec -it <pod-name> -n todo -- /bin/bash
curl http://user-service:8002/health
```

### 9.4 Delete and Redeploy

```bash
# Delete all resources (keep namespace)
kubectl delete all -n todo

# Delete namespace and everything
kubectl delete namespace todo

# Redeploy everything
kubectl apply -f k8s/
```

---

## 10. Production Considerations

### 10.1 Image Registry

- Use private Docker registry (ACR, ECR, GCR)
- Use image pull secrets for authentication
- Tag images with versions (not just "latest")

### 10.2 Resource Limits

- Set appropriate resource requests/limits
- Use HorizontalPodAutoscaler for scaling
- Monitor resource utilization

### 10.3 High Availability

- Use multiple replicas per service
- Use anti-affinity for pod distribution
- Configure PodDisruptionBudgets

### 10.4 Logging and Monitoring

- Implement centralized logging (ELK, Splunk)
- Set up monitoring and alerting (Prometheus, Grafana)
- Configure distributed tracing (Jaeger)

### 10.5 Networking

- Use Network Policies to restrict traffic
- Configure CORS appropriately
- Use TLS/HTTPS certificates

---

## References

**Related Documents:**
- `architecture.md` - System architecture
- `database-schema.md` - Database schema
- `api-specification.md` - API endpoints

**Kubernetes Resources:**
- Kubernetes Documentation: https://kubernetes.io/docs/
- kubectl Cheat Sheet: https://kubernetes.io/docs/reference/kubectl/cheatsheet/
- Deployment: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- StatefulSet: https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
- ConfigMap & Secret: https://kubernetes.io/docs/concepts/configuration/

---

_This deployment guide provides complete instructions for running ToDo on Kubernetes._

_Always test deployments in development before applying to production._
