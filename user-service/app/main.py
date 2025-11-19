from fastapi import FastAPI

from app.routes import auth, users
from app.middleware.exceptions import add_exception_handlers

app = FastAPI(
    title="user-service",
    description="User authentication and profile management",
    version="1.0.0"
)

# Register exception handlers for consistent error responses
add_exception_handlers(app)


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "user-service"}


@app.get("/")
async def root():
    return {"service": "user-service", "message": "Hello from User Service"}


app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
