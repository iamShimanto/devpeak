<!--
When to use: for one service's health endpoint — copy it, fill in the dependencies, and prove a dead dependency turns the answer down.
When not to use: for a check that only says the process is alive; the endpoint must prove its dependencies work.
-->

# Health check — <service>

- **Endpoint:** `GET /health`
- **Called from:** outside the service, the way the deploy and the monitor call it.

## Answer shape

```json
{
  "status": "healthy | degraded | down",
  "version": "<deployed version>",
  "checked_at": "<time>",
  "dependencies": [
    { "name": "db", "status": "up | down", "checked_at": "<time>" },
    { "name": "queue", "status": "up | down", "checked_at": "<time>" }
  ]
}
```

## Dependencies (one cheap, read-only probe each)

| Dependency | Probe | Must never |
| --- | --- | --- |
| db | short read that proves the connection | write data, run a slow query |
| queue | short read that proves the connection | write data, run a slow query |
| cache | short read that proves the connection | write data, run a slow query |

## States

| State | Meaning | What happens |
| --- | --- | --- |
| healthy | Everything works | Traffic flows |
| degraded | The service works, a dependency is struggling | Traffic flows, and someone is told |
| down | The service or a needed dependency is down | Traffic stops |

## Proof

- [ ] Endpoint called from outside the service: <result>
- [ ] Dead-dependency proof: <dependency> stopped, answer turned down: <date>

