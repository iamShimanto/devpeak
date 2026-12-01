<!--
When to use: when one part of the system must react to something another part did — a record created, a payment settled — without the two calling each other directly.
When not to use: for a synchronous request that needs an answer now — call the service directly; for work on a clock, use the cron-job template.
-->

# Event handler: <EventName>

This spec defines one event handler for `<EventName>` — the event it consumes, what it does, ordering, and duplicate delivery.

## Event

- Event name: `<EventName>`; published by `<publisher, e.g. <Service> when <trigger>>`.
- Payload fields: `<field>` (`<type>`, `<meaning>`), one line per field — ids and the changed values only.
- The payload never carries secrets, full records, or file bytes; the handler re-reads what it needs.
- Event version: `<version>`; an unknown version is dead-lettered, never processed on a guess.

## What the handler does

- Step 1: load `<record>` by `<id-field>`; if it is gone, finish successfully — the event is already moot.
- Step 2: check `<guard, e.g. the record is still in state <state>>`; if not, finish without acting.
- Step 3: `<main-action, e.g. update <related-record> / enqueue <JobName> / send <notification>>`.
- The handler does this one reaction only; a second reaction to the same event is a second handler.

## Ordering

- Events for the same `<aggregate-id, e.g. the same <Resource> id>` are processed in publish order; events for different aggregates may run in parallel.
- Ordering is enforced by `<mechanism, e.g. a per-aggregate queue / a sequence number the handler checks>`.
- If an event arrives out of order (sequence `<n>` after `<n+1>` already applied), the handler `<skips it | buffers it | re-applies in order>` — pick one and state it.
- The handler never assumes it runs in the same process, or even the same deploy, as the publisher.

## Duplicate delivery

- Delivery is at-least-once: the same event may arrive twice, and the handler must cope.
- Deduplication key: `<key, e.g. <event-id>>`, stored in `<storage>` before the side effect runs.
- If the key already exists, the handler returns success without repeating the side effect.
- Side effects are written to be safe to repeat: `<how, e.g. an upsert keyed on <field>, a status check before acting>`.

## Failure behaviour

- A transient failure (dependency down, timeout) retries per `<retry-policy>`; a permanent failure (bad payload, unknown type) does not retry.
- After the last retry, the event goes to `<dead-letter-store>` and `<alert-channel>` is notified within `<minutes>`.
- A failed event never blocks other aggregates: ordering is per aggregate, and a poison event is parked, not retried forever.
- Every attempt logs `<log-fields, e.g. event id, aggregate id, attempt, error>`; the final failure logs the full payload.

## Tests to write

- Happy path, missing record, guard already satisfied, and an event with an unknown version.
- The same event delivered twice and two events for one aggregate delivered out of order.
- A transient failure that succeeds on retry, and a permanent failure that lands in the dead-letter store.
