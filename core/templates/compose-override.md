<!--
When to use: when a service needs production-only changes to its compose file — overrides that belong in a separate file, never edited into the base.
When not to use: do not use it as the base compose file itself (use docker-compose.md), or for a one-off local tweak (use a local override file that is never committed).
-->

# Compose Override — <Service name> (Production)

Production overrides for <service name>, applied on top of `docker-compose.yml`. Each override exists for a reason — never copy one into the base file, and never add an override without writing its reason here.

## How to use it

```bash
# TODO: the exact command that starts the service with the override applied.
docker compose -f docker-compose.yml -f docker-compose.override.yml up -d
```

- <Base file: `docker-compose.yml` — shared, development-friendly defaults.>
- <Override file: `docker-compose.override.yml` — production only, applied second so it wins.>

## Overrides

### <Service 1: e.g. app>

```yaml
services:
  <service>:
    # <What changes from development, and why — one comment per change.>
    <key>: <production value>
```

- **What changes:** <The value in development, and the value in production.>
- **Why:** <The reason — e.g. production needs the real port, the real secret, or a tighter limit.>

### <Service 2: e.g. database>

```yaml
services:
  <service>:
    # <What changes from development, and why.>
    <key>: <production value>
```

## What production changes, and what it does not

| Area | Development | Production (this file) |
| ---- | ----------- | ---------------------- |
| <e.g. Ports> | <Dev value.> | <Production value, and why.> |
| <e.g. Volumes> | <Dev value.> | <Production value, and why.> |
| <e.g. Environment> | <Dev value.> | <Production value — secrets come from the secret store, never this file.> |

## Rules

- <No secrets in this file: production secrets come from the secret store or the deployment environment.>
- <No image tags that move: production pins an exact version, never `latest`.>
- <Every override has a reason written next to it; an override without a reason is removed.>

## Verify it

- <Check 1: the service answers its health endpoint after `up -d` with the override applied.>
- <Check 2: the running config matches this file — e.g. `docker compose config` shows the production values.>
