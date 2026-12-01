<!--
When to use: when clients must prove who they are to a service — one contract per service, fixing the method, token lifetimes, and refresh rules.
When not to use: do not use it for internal service-to-service trust that needs no user identity; that belongs in the service contract. This is about client authentication.
-->

# Authentication contract — <Service or API>

<One or two sentences: the service this covers, and who its clients are.>

## Method

- Scheme: <e.g. session cookie / Bearer token / API key>
- How the client sends it: <e.g. Authorization: Bearer <token>>
- How the client obtains it: <e.g. POST /auth/login with email and password>

## Token lifetimes

| Token | Lifetime | What it grants |
| ----- | -------- | -------------- |
| <e.g. access token> | <e.g. 15 minutes> | <what it may do> |
| <e.g. refresh token> | <e.g. 30 days> | <only used to get a new access token> |
| <e.g. API key> | <e.g. until revoked> | <what it may do> |

## Refresh rules

<How refresh works, when it fails, and what the client must do then — e.g. a rotated refresh token is single-use; reuse of an old one revokes the whole session.>

## Revocation and logout

<How a token or session is revoked — logout endpoint, admin revocation, and what happens to outstanding tokens.>

## Failures

| Situation | Response | Client action |
| --------- | -------- | ------------- |
| <e.g. expired token> | <e.g. 401 INVALID_TOKEN> | <refresh, then retry once> |
| <e.g. revoked session> | <e.g. 401 SESSION_REVOKED> | <send the user to login> |

## Rules the client must follow

<The non-negotiables — e.g. never store tokens in localStorage, never log a token, always use HTTPS.>
