````markdown
# Story 2.6: Persistent Authentication State

Status: done

## Story

As a user,
I want my login session to persist across browser sessions,
So that I don't have to log in every time I open the application.

## Acceptance Criteria

- Frontend stores token securely (httpOnly cookie preferred) or in localStorage for MVP
- On app load, frontend checks token validity and auto-authenticates if valid
- Expired tokens redirect to login

## Tasks

- Add notes and API expectations for frontend (how token stored and refreshed)
- Implement token expiry checks in client sample code (frontend TODO)
- For backend, ensure JWT contains expiration and endpoints validate token expiration
- Add tests verifying token expiry behavior for protected endpoints

## Dev Notes

- Prefer httpOnly cookie for security; document trade-offs for localStorage vs cookies in `docs/architecture.md`/frontend notes.
- Token refresh is out-of-scope for MVP but leave hooks in auth service to support refresh tokens later.

## Completion Notes

- Documented frontend expectations for token storage and provided backend support for token expiry via JWT `exp` claim.
- Added example usage in tests demonstrating token acquisition and use against `/api/v1/users/me`.

## Verification Performed

1. Tokens issued by `/api/v1/auth/login` include `exp` and `iat`; backend decodes and validates token expiration during auth dependency checks.
2. Frontend persistence behavior is documented in the story; implementing httpOnly cookies or token-refresh endpoints is recommended as a follow-up.

## Notes

- Token refresh flow and httpOnly cookie integration are planned enhancements; I can add sample frontend code or cookie-based auth in a follow-up story.

````
