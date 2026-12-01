<!--
When to use: when a service starts — copy it, wire the logger to this shape, and prove the redaction with a fake credential.
When not to use: for unstructured prints; every service logs in one shape, from the start.
-->

# Logging config — <service>

## Shape (one line per event, same shape in every service)

```json
{
  "time": "<ISO time>",
  "level": "error | warn | info | debug",
  "service": "<service>",
  "request_id": "<id from the edge>",
  "message": "<what happened>"
}
```

## Levels

| Level | Means | When |
| --- | --- | --- |
| error | Something failed | A failure, with what failed |
| warn | Trouble ahead | A retry, a slow dependency, a budget near its line |
| info | What happened | A deploy, a job done, a user action that matters |
| debug | Detail for debugging | Behind a flag, off in production |

## Redaction (never logged)

Field names that are redacted before the line is written:

- `secret`, `token`, `password`, `passwd`
- Any field holding personal data the service does not need in its logs

## Destination

- **Logs go to:** <file / collector / platform stream>
- **Confirmed:** <date, a line written by the service appeared there>

## Redaction proof

- [ ] A fake credential logged through the logger: the output holds the field name and a redacted marker, never the value. <date>

