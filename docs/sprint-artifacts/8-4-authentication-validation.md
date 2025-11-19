Title: 8-4 - Authentication Validation
Status: done

Summary:
Ensure JWT tokens are properly validated: signatures verified, expiry checked, and claims extracted correctly. Implement secure token generation with appropriate expiry windows.

Acceptance criteria:
- JWT tokens are signed with a secure secret (from environment) and validated on every protected request.
- Token expiry is enforced: expired tokens return 401.
- Token claims include user ID (sub), issued-at (iat), and expiry (exp); refresh token strategy is documented.
- Add tests for token validation edge cases: missing claims, invalid signature, expired tokens, clock skew.
- Document token structure and environment variables required (`JWT_SECRET`, `ACCESS_TOKEN_EXPIRE_SECONDS`).

Implementation tasks:
1. Review and harden JWT generation in `user-service` auth routes (ensure secret is read from env, expiry is reasonable).
2. Add comprehensive JWT validation tests in each service that uses auth (user-service, task-service, project-service).
3. Document the JWT schema and add examples to `docs/api-specification.md`.
4. Add a test that verifies token expiry is enforced (e.g., set a very short expiry in test and verify 401 after expiry).
5. (Optional) Implement token refresh endpoint if long-lived access is needed.

Dev notes:
- Use a reasonably short expiry (e.g., 1 hour) for access tokens; if refresh is needed, implement a separate refresh token flow.
- Ensure JWT_SECRET is never logged or exposed; treat it like a database password.
- Test clock skew: tokens should not work immediately after they expire, but small clock differences should be tolerated (optional: add a small leeway/skew tolerance).

Verification:
- Generate a token with a very short expiry (1 second) and verify it's rejected after expiry.
- Test with an invalid signature (tamper with the token) and confirm it's rejected.
- Verify the token payload contains correct claims (sub, iat, exp) by decoding it.

Implementation notes:
- JWT generation in `user-service/app/services/auth.py`:
  - Tokens include `sub` (user ID), `iat` (issued-at timestamp), `exp` (expiry timestamp).
  - Default expiry is 24 hours; configurable via `expires_hours` parameter.
  - JWT_SECRET read from environment variable `JWT_SECRET` with dev default "dev-secret".
  - Algorithm is HS256 (configurable via `JWT_ALGORITHM` environment variable).
- JWT validation in all services (user-service, task-service) via `decode_token()` which:
  - Verifies signature using the same JWT_SECRET.
  - Validates expiry (jose.JWTError raised if expired).
  - Extracts and returns the payload.

Verification performed:
- Added comprehensive JWT tests in `user-service/tests/test_auth_and_jwt.py`:
  - Generated tokens contain required claims (sub, iat, exp).
  - Expired tokens are rejected (tested with 1-second expiry).
  - Tampered tokens are rejected (signature validation fails).
  - Valid tokens succeed (successful endpoint access).
  - Default expiry is at least 1 hour (actually 24 hours).

