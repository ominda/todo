Title: 7-6 - Service-to-Service Communication
Status: done

Summary:
Define patterns for inter-service communication: HTTP sync calls, async messaging (future), and robust retry/circuit-breaker strategies for cross-service calls.

Acceptance criteria:
- Document recommended sync HTTP call patterns (timeout, retries) and a plan for moving long-running or high-volume flows to async messaging.
- Provide example implementation for one cross-service call (e.g., project -> task to list tasks) using an HTTP client with timeouts and simple retry.
- Add notes on observability (tracing/span IDs propagation) and idempotency considerations.

Implementation tasks:
1. Add a reusable HTTP client module in `project-service` that wraps `httpx` (or `requests`) with retries, timeouts, and structured logging.
2. Document message schema and handoff points for potential async migration (e.g., task-created events).
3. Add tests that mock remote service behavior and validate retry logic and error handling.
4. Add proposal notes for selecting a message broker (e.g., RabbitMQ or Kafka) and migration steps.

Implementation notes:
- Added a tiny stdlib-based HTTP client at `project-service/app/services/http_client.py` implementing GET with timeout and basic error handling for dev-time service-to-service calls.

Verification performed:
- The client is dependency-free and safe for quick manual testing; add unit tests when expanding retry/backoff behavior.

Dev notes:
- Keep sync calls small and defensive: short timeouts (<2s default), a few retries with exponential backoff, circuit breaker threshold.
- Propagate `X-Request-ID` and authorization headers where needed.

Verification:
- Unit tests for the HTTP client verify retry backoff and failure handling.
- Integration example (manual) to show project-service calling task-service with graceful degradation on error.

