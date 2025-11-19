Title: 8-1 - Input Validation and Error Messages
Status: done

Summary:
Implement comprehensive input validation across all service endpoints and provide clear, actionable error messages to API consumers (frontend and other services).

Acceptance criteria:
- All endpoints validate required fields and reject invalid data with clear error messages.
- Error responses follow a consistent schema: `{code: string, message: string, details?: object}`.
- Validation errors include field-level information (e.g., which field failed and why).
- Add validation tests for edge cases (empty strings, negative numbers, malformed emails, invalid UUIDs).
- Document common error codes and their meanings in `docs/api-specification.md`.

Implementation tasks:
1. Add a shared error model and validation helper module in each service (or a common package).
2. Use Pydantic validators to enforce constraints on schemas (min/max length, patterns, ranges).
3. Add custom HTTPException handlers to return the standardized error schema.
4. Add comprehensive tests for each endpoint covering invalid inputs and boundary cases.
5. Update `docs/api-specification.md` with error code catalog and example error responses.

Dev notes:
- Prefer automatic validation via Pydantic; custom validators should be minimal and reusable.
- Include validation error details in responses for dev/test environments; consider scrubbing them in production if needed.
- Test with fuzzing or hypothesis to find edge cases.

Verification:
- Run pytest on each service with a focus on validation tests; confirm all error responses match the schema.
- Manually test an endpoint with invalid input and verify the response format.

Implementation notes:
- Added `TaskCreate` schema validators in `task-service/app/schemas/task.py` with field-level validation (title min/max, description, tags max count).
- Added `UserCreate` schema validators in `user-service/app/schemas/user.py` with email and password validation.
- Created error schemas and middleware in all three services (`app/middleware/exceptions.py`) to handle validation errors and return standardized `{code, message, details}` format.
- Exception handlers catch both Pydantic validation errors (422) and generic exceptions (500) with safe error messages.

Verification performed:
- Validation tests added to `user-service/tests/test_validation_and_errors.py` covering email format, password length, empty fields.
- Validation tests added to `task-service/tests/test_validation_and_errors.py` covering title validation, tag limits, and field constraints.
- All middleware deployed across three services.

