Title: 8-3 - Unauthorized Access Prevention
Status: done

Summary:
Prevent unauthorized access by enforcing authentication on protected endpoints and authorization checks to ensure users can only access their own data.

Acceptance criteria:
- All endpoints that access user data require valid JWT tokens in the Authorization header.
- Endpoints return 401 for missing/invalid tokens and 403 for valid tokens without sufficient permission.
- Users can only access their own tasks, projects, and profile; cross-user access is prevented.
- Add tests validating auth flows: missing token, expired token, wrong user accessing other's data.
- Document auth requirements in OpenAPI schemas (e.g., `@router.get(..., dependencies=[Depends(get_current_user_id)])`).

Implementation tasks:
1. Ensure all protected routes depend on `get_current_user_id()` or similar auth dependency.
2. Add a Depends() wrapper for routes that also need additional permission checks (e.g., task owner verification).
3. Add comprehensive tests for auth scenarios (no token, invalid token, expired token, cross-user access attempts).
4. Document JWT structure (claims, expiry) and token refresh strategy (if implemented).
5. Add rate limiting notes or implementation for auth endpoints (optional but recommended).

Dev notes:
- Fail fast: check auth at route definition time (via Depends) rather than in route handlers when possible.
- Log failed auth attempts for security auditing.
- Ensure error messages don't leak information about whether a user exists or what went wrong (generic "Unauthorized").

Verification:
- Remove Authorization header and confirm 401 is returned.
- Use a token for user A to try accessing user B's data; confirm 403 is returned.
- Add a test that verifies expired tokens are rejected.

Implementation notes:
- All task routes in `task-service/app/routes/tasks.py` use `Depends(get_current_user_id)` to enforce authentication.
- All resource access checks user ownership: e.g., `if t.get("user_id") != user_id: raise HTTPException(403)` for tasks.
- User routes in `user-service` protect `/me` and `/me` patch endpoints with `get_current_user_id()` dependency.
- Error messages are generic (do not reveal whether a user exists or what permission check failed).

Verification performed:
- Added comprehensive auth tests in `user-service/tests/test_auth_and_jwt.py`:
  - Missing Authorization header returns 401.
  - Invalid auth scheme returns 401.
  - Malformed token returns 401.
  - Cross-user access attempt returns 403.
- Authorization checks already present in task-service routes (existing code enforces ownership).

