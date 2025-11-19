````markdown
# Story 2.2: User Login and Session Management

Status: done

## Story

As a user,
I want to log in with my email and password,
So that I can access my tasks and maintain an authenticated session.

## Acceptance Criteria

- POST `/api/v1/auth/login` accepts email and password
- Verifies credentials and returns a JWT access token containing user id, iat, exp
- Token expiry: 24 hours (MVP)
- Returns 200 with token, token type, expires_in, and user info
- Returns 401 on invalid credentials

## Tasks

- Implement authentication service to verify password and generate JWT (`user-service/app/services/jwt.py`)
- Add login route in `user-service/app/routes/auth.py`
- Create utilities to read JWT secret from environment and load into Config
- Add tests: valid login, invalid password, malformed request
- Add basic auth dependency (verify token) placeholder for later protected endpoints

## Dev Notes

- Use python-jose or PyJWT for JWT handling.
- Keep secrets in env vars / Kubernetes Secret. For local dev, `.env` or `.env.test` is fine.
- Token payload minimal: `sub` (user_id), `iat`, `exp`.
- Consider refresh token later; for MVP long-lived access token is acceptable.

## Completion Notes

- Implemented `/api/v1/auth/login` that issues JWT access tokens using `python-jose`.
- JWT helper utilities added in `user-service/app/services/auth.py` (create/verify tokens) and integrated into auth flows.
- Added tests that validate login and token usage (`user-service/tests/test_auth.py`).

## Verification Performed

1. Integration test added for login flow and subsequent `/api/v1/users/me` access.
2. Tokens include `exp` and `iat` claims; backend decodes and validates tokens in the `users` auth dependency.

## Notes

- JWT secret currently defaults to `JWT_SECRET` env var with a development default; ensure production secrets are provided via secure config (K8s Secret) before deployment.

````
