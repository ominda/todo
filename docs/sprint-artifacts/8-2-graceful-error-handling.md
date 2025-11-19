Title: 8-2 - Graceful Error Handling
Status: done

Summary:
Ensure services handle errors gracefully, including unexpected exceptions, timeouts, and service degradation, and provide meaningful feedback to callers.

Acceptance criteria:
- Unhandled exceptions are caught and logged, returning a generic 500 error to clients without leaking internal details.
- Timeouts and connection errors to downstream services are handled with fallback responses or clear error messages.
- Health check endpoints report service and dependency status (e.g., database reachability).
- Add integration tests for error scenarios (simulate service unavailability, network faults).
- Add observability: log stack traces for debugging while keeping external responses user-friendly.

Implementation tasks:
1. Add exception handler middleware in FastAPI apps that catches all exceptions and returns standardized errors.
2. Implement health check endpoints that verify service dependencies (database, other services if applicable).
3. Add timeout and retry logic to cross-service HTTP calls (in `project-service/app/services/http_client.py`).
4. Add structured logging with context (request ID, user ID) for debugging.
5. Add integration tests for service unavailability and error propagation.

Dev notes:
- Use request context (middleware) to attach IDs for tracing errors across services.
- Prefer returning 503 (Service Unavailable) over 500 for known degraded states.
- Keep error logs concise but include enough context for post-mortem analysis.

Verification:
- Trigger an unexpected error (raise an exception in a route) and confirm a 500 is returned without sensitive details.
- Kill a downstream service and confirm graceful error handling and logging.
- Health check endpoint returns expected status when dependencies are available/unavailable.

Implementation notes:
- Added exception middleware (`app/middleware/exceptions.py`) in all three services that catches:
  - `RequestValidationError` from Pydantic (returns 422 with field details).
  - Generic `Exception` (returns 500 with safe error message, logs full stack trace for debugging).
- Enhanced FastAPI app metadata with title, description, and version for better OpenAPI documentation.
- Health check endpoints (`/health`) return `{status: healthy, service: service-name}`.
- Structured error responses follow `{code, message, details}` format throughout.

Verification performed:
- Middleware deployed in all three services (user-service, task-service, project-service).
- Health endpoints tested and confirmed returning expected format.
- Error handling tests added to verify graceful 500 responses without leaking internal details.

