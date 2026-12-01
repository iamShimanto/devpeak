<!--
When to use: when a project needs users to sign in and stay signed in — login, logout, and session refresh for one service.
When not to use: for API-key or third-party OAuth-only access — those need their own spec; for per-route permission checks, use the middleware-spec template.
-->

# Auth endpoints: <Service> login, logout, and refresh

This spec defines the login, logout, and refresh endpoints for `<Service>`, including flows, tokens, cookies, and every failure case.

## Endpoints

- `POST /api/auth/login` — checks credentials and starts a session.
- `POST /api/auth/logout` — ends the current session.
- `POST /api/auth/refresh` — exchanges a valid refresh token for a new session.
- All three accept and return JSON, except where a cookie is set; none of them requires an existing session except logout and refresh.

## Login flow

- Request body: `<identifier-field>` and `<password-field>`; both are required strings.
- On success: create a session lasting `<session-lifetime>`, set the `<session-cookie-name>` cookie, and return `200` with `<user-fields>`.
- Passwords are checked with `<hashing-algorithm>`; comparison must take constant time and never reveal whether the identifier or the password was wrong.
- After `<failed-attempts>` failed logins for one identifier, lock or delay further attempts for `<lockout-duration>` and log the event.

## Tokens and cookies

- Session cookie: `HttpOnly`, `Secure`, `SameSite=<value>`, path `<path>`, expiry `<expiry>`; the token value is `<token-format>`.
- Refresh token: stored `<where>`, lifetime `<refresh-lifetime>`, rotated on every refresh; the old token stops working immediately.
- Never put a password, a refresh token, or a role list the client should not trust into a readable cookie or response field.
- Token storage on the server is `<storage>`; a token the server cannot find is invalid, never silently accepted.

## Logout flow

- Logout deletes the session server-side, clears the session cookie, and returns `200` (or `204`) even if the session already ended.
- Logout must also invalidate the refresh token, so a stolen refresh token cannot revive the session afterwards.
- After logout, the old session cookie returns `401` on every protected route.

## Failure cases

- Wrong credentials: `401` with a generic message such as `<generic-message>`; never say which field was wrong.
- Missing fields: `400` naming the missing field; malformed JSON: `400`.
- Locked account: `423` or `429` with `<retry-after-behaviour>`; too many attempts from one IP: `429`.
- Expired or unknown refresh token: `401` and the client must send the user to login, not retry refresh in a loop.

## Tests to write

- Login success, wrong password, unknown identifier, missing field, locked account, and logout-then-reuse of the old cookie.
- Refresh success with rotation, refresh with a reused old token, and refresh with an expired token.
- Test that the session cookie flags are set exactly as specified on login.
