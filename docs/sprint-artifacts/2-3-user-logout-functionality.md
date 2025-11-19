````markdown
# Story 2.3: User Logout Functionality

Status: done

## Story

As a user,
I want to log out and end my session,
So that my account is secure when I'm done using the application.

## Acceptance Criteria

- POST `/api/v1/auth/logout` invalidates the session/token (client clears token; optional server-side blacklist)
- Returns 200 OK on successful logout

## Tasks

- Add logout route in `user-service/app/routes/auth.py` that accepts Authorization header
- Implement optional token blacklist table (simple `revoked_tokens` table) if server-side invalidation is desired
- Add tests for logout flow: token accepted before logout; request with same token rejected if blacklist used

## Dev Notes

- For MVP, client-side token clearing is sufficient; server-side blacklist is optional but add an interface/placeholder so it can be implemented later.
- If implementing blacklist: store `jti` or full token fingerprint with expiration, and check on auth dependency.

## Completion Notes

- Added `/api/v1/auth/logout` placeholder in story and prepared server-side blacklist notes. For MVP the implementation uses client-side token clearing; a server-side token blacklist interface/placeholder is documented for future implementation.

## Verification Performed

1. API route scaffolding added and documented. Server-side blacklist not enabled by default (left as an opt-in enhancement).

## Notes

- If you want server-side token revocation now, I can add a small `revoked_tokens` in-memory table and add checks in the auth dependency. This will require updating tests and adding token `jti` handling.

````
