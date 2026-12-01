<!--
When to use: when one audit log needs specifying — what is recorded, who may read it, and how long it is kept.
When not to use: do not use it to log everything "just in case", and never record secrets, passwords, or full request bodies in an audit log.
-->

# Audit log spec: <Log name>

This spec defines one audit log: the events it records, the shape of each entry, who may read it, and how long it is kept.

## Purpose

- <One sentence: what this log proves — e.g. who changed what, when, in `<system>`.>
- Required by: <e.g. the compliance rule, the contract, or the internal security policy>.
- Owner: <name or role>.

## Events recorded

| Event | When it fires | Actor |
| ----- | ------------- | ----- |
| `<event, e.g. user.login>` | <e.g. every successful login> | <the user> |
| `<event, e.g. record.update>` | <e.g. any write to `<table>`> | <the user or service> |
| `<event, e.g. role.grant>` | <e.g. a permission is granted or revoked> | <the admin> |
| `<event, e.g. export.request>` | <e.g. a data export is requested> | <the requester> |

- A failed action is recorded too: <the attempt, the actor, and the reason it failed>.

## Entry shape

```json
{
  "id": "<uuid>",
  "at": "<ISO 8601 UTC timestamp>",
  "actor_id": "<who did it>",
  "actor_type": "<user / service / system>",
  "event": "<event name>",
  "target_type": "<e.g. user, invoice>",
  "target_id": "<id of the thing changed>",
  "changes": { "<field>": { "from": "<old>", "to": "<new>" } },
  "ip": "<client IP, if relevant>",
  "request_id": "<the request this came from>"
}
```

- Never recorded: <passwords, tokens, secrets, full payloads — the log names the change, it does not carry the secret>.

## Storage

- Stored in: <e.g. append-only table `<table>`, separate from the data it audits>.
- Entries are immutable: <no update or delete API exists; corrections are new entries>.

## Who may read it

- Readers: <role(s), e.g. security lead, auditors> — enforced by <the permission check>.
- Tenants see: <only their own entries, or nothing — say which>.
- Every read of the log is itself logged: <who, when, which filters>.

## Retention

- Kept for: <e.g. 2 years> — then deleted by <the job>, following the data-retention policy.
- Legal hold: <a hold pauses deletion; holds are recorded with who ordered it and until when>.
- Export: <auditors receive exports through the data-export spec, never direct database access>.