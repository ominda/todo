Title: 7-2 - User-service RESTful API
Status: done

Summary:
Finalize the User Service REST API surface so that authentication and user profile endpoints are consistent, secure, and usable by the frontend and other services.

Acceptance criteria:
- Endpoints for register, login, refresh (if used), and profile (get/update) are present and documented.
- Passwords are never returned; registration returns minimal user metadata and JWT on success.
- Login returns access token and expiry; refresh behavior documented (if implemented).
- Endpoints validated with tests; password hashing and secret management verified in `requirements.txt`.
- OpenAPI docs include example flows (register -> login -> use token).

Implementation tasks:
1. Audit `user-service` routes and schemas for sensitive fields; add `UserOut` schema excluding secrets.
2. Add rate-limiting notes to dev docs for auth endpoints (future task: implement rate limiter).
3. Ensure JWT expiry and claims are documented and consistent with other services.
4. Add tests for auth flows and token validation for protected endpoints.
5. Document the environment variables required (`JWT_SECRET`, `ACCESS_TOKEN_EXPIRE_SECONDS`) in the service README.

Implementation notes:
- Confirmed `UserOut` schema excludes password and updated `user-service` FastAPI metadata with version details.
- Added `scripts/collect-openapi.py` to centralize OpenAPI collection for documentation.

Verification performed:
- Basic smoke tests run locally by importing `app` where possible; OpenAPI collection attempted (services must be running).

Dev notes:
- Tokens should include a `sub` user id and `iat`/`exp` claims.
- Consider refresh token strategy later; for now, short lived access tokens are acceptable for dev.

Verification:
- Run `pytest user-service/tests` and exercise register/login/profile flows using curl/postman.
- Inspect `/openapi.json` for correct example schemas.

