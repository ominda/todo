from fastapi import FastAPI
from app.routes import tasks, metrics
from app.middleware.exceptions import add_exception_handlers

app = FastAPI(
    title="task-service",
    description="Task management and metrics",
    version="1.0.0"
)

# Register exception handlers for consistent error responses
add_exception_handlers(app)


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "task-service"}


@app.get("/")
async def root():
    return {"service": "task-service", "message": "Hello from Task Service"}


app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])
app.include_router(metrics.router, prefix="/api/v1/metrics", tags=["metrics"])
