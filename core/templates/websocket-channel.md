<!--
When to use: when one live feature needs two-way messages — chat, live updates, collaborative editing — over a single persistent connection.
When not to use: for a request that can be answered once and forgotten — use a REST endpoint; for server-to-client-only updates, consider polling or server-sent events first.
-->

# WebSocket channel: <Channel>

This spec defines one WebSocket channel, `<Channel>` — the messages in each direction, auth, reconnect, and ordering.

## Connection

- Endpoint: `<ws-url, e.g. wss://<host>/ws/<channel>>`; subprotocol `<name, if any>`; the connection is opened by `<who, e.g. a signed-in client after login>`.
- Authentication happens at connect time with `<mechanism, e.g. the session cookie / a token in the first message>`; an unauthenticated connect is closed with code `<code>` and reason `<reason>`.
- A connection belongs to one `<scope, e.g. user / <Resource> id>`; joining a scope the caller may not see is refused, never silently downgraded.
- The server sends a `hello` message on connect with `<fields, e.g. connection id, server time, supported message versions>`; the client must wait for it before sending.

## Messages: client to server

- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); the server replies with `<reply-type>` or an error.
- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); the server replies with `<reply-type>` or an error.
- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); the server replies with `<reply-type>` or an error.
- An unknown message type gets an error reply with code `<CODE>`; the connection stays open.
- A malformed message gets an error reply naming the problem; three malformed messages in a row close the connection.

## Messages: server to client

- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); sent when `<trigger>`.
- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); sent when `<trigger>`.
- `<message-type>` — fields: `<field>` (`<type>`, `<meaning>`); sent when `<trigger>`.
- Server messages carry a `seq` number (see ordering) and a `type`; the client ignores types it does not know, so new types are backwards-compatible.
- The server never pushes a full state dump unprompted after the first one; updates are deltas, and the first message after connect is `<initial-state-shape>`.

## Ordering and delivery

- Messages on one connection are delivered in order, numbered by `seq` starting at `<n>`; the client buffers and applies them in `seq` order.
- If the client sees a gap in `seq`, it `<requests a resync with <message> | reconnects>`; the server answers with `<resync-response>`.
- Delivery is at-least-once across reconnects: after reconnect, the server replays missed messages from `<where, e.g. the last <n> messages / since <seq>>`.
- A message the server sends twice must be safe for the client to apply twice — updates are idempotent by `<key>`.

## Reconnect and heartbeat

- The client sends a `ping` every `<seconds>`; the server replies `pong`; a missing `pong` after `<seconds>` means the client reconnects.
- On reconnect, the client sends `<resume-message>` with its last received `seq` and its `<auth-token>`; the server resumes or tells it to start fresh.
- Reconnect uses backoff: `<delays, e.g. 1s, 2s, 5s, then every 30s>`; after `<n>` failed attempts the client shows `<user-facing-state>`.
- A connection idle for `<duration>` with no messages is closed by the server with code `<code>`; the client treats it as a normal reconnect.

## Close, errors, and limits

- Close codes: `<code>` normal, `<code>` unauthenticated, `<code>` forbidden scope, `<code>` server shutting down.
- A client that sends more than `<n>` messages per `<window>` is rate-limited per the rate-limit-spec template and then disconnected.
- The server caps concurrent connections at `<n>` per `<scope>`; beyond that, a new connect is refused with code `<code>`.
- Every connect, disconnect, and error is logged with `<log-fields, e.g. connection id, user id, scope, code>`; message contents are never logged.

## Tests to write

- Connect, authenticate, exchange one message each way, and a clean close.
- Reconnect after a dropped connection with a `seq` gap: missed messages are replayed once, in order, with no duplicates applied.
- Unauthenticated connect, forbidden scope, malformed message, and a flood of messages past the rate limit.
