# Makefile - docker build helpers

.PHONY: build-user build-task build-project build-frontend build-all

BUILD_TAG=dev

build-user:
	docker build -t todo-user-service:$(BUILD_TAG) -f user-service/Dockerfile user-service

build-task:
	docker build -t todo-task-service:$(BUILD_TAG) -f task-service/Dockerfile task-service

build-project:
	docker build -t todo-project-service:$(BUILD_TAG) -f project-service/Dockerfile project-service

build-frontend:
	docker build -t todo-frontend:$(BUILD_TAG) -f frontend/Dockerfile frontend

build-all: build-user build-task build-project build-frontend
	@echo "Built all images with tag $(BUILD_TAG)"
