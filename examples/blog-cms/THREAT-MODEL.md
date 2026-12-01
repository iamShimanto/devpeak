# Threat model: blog-cms

## Assets

- Posts — titles, bodies, authors, published state.
- Member accounts — login credentials for alice, bob, and admin (dev-only example values).

## Actors

- Author (alice, bob): signs in, writes drafts, publishes their own posts.
- Admin: publishes or removes any post.
- Reader: reads published posts without signing in.
- Attacker: tries to change another author's post, read a draft, or smuggle markup onto the page.

## Entry points

- GET / — the rendered page, with an optional search term echoed back.
- GET /api/posts — published posts, public.
- GET /api/posts/:id — published posts public; drafts need author or admin.
- POST /api/posts — Bearer token required.
- PUT /api/posts/:id, DELETE /api/posts/:id — Bearer token plus author or admin required.
- POST /api/login — username and password in the body.

## Threats

| Threat | Mitigation | Accepted risk |
| --- | --- | --- |
| Markup smuggled onto the page | Everything rendered is escaped — titles, bodies, authors, search terms; the pentest proves the search echo is escaped | — |
| Member changes another author's post | Author-or-admin check on every change and removal; the pentest proves it | — |
| Draft read by another reader | Drafts return 404 to anyone but the author or an admin | — |
| Unauthenticated post creation | Creation returns 401 without a token; the pentest proves it | — |
| Weak dev-only credentials in the example | Short wordy values, clearly labelled dev-only; real deployments use env secrets and password hashing | Accepted: example credentials are dev-only and must be replaced before any real use (owner: example maintainer) |
