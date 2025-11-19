from fastapi import FastAPI
from .routes import projects
from .middleware.exceptions import add_exception_handlers

app = FastAPI(
    title="project-service",
    description="Project and category management",
    version="1.0.0"
)

# Register exception handlers for consistent error responses
add_exception_handlers(app)

app.include_router(projects.router)


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "project-service"}


@app.get("/")
async def root():
    return {"service": "project-service", "message": "Hello from Project Service"}
