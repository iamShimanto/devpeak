<!--
When to use: when a domain event is published for other services to consume — one contract per event, fixing its name, payload, and ordering guarantees.
When not to use: do not use it for a webhook to an outside party; that is the webhook contract. This is for events inside the system.
-->

# Event contract — <event.name>

<One or two sentences: what happened in the world when this event fires, and why other services care.>

## Identity

- Event name: `<domain>.<entity>.<past-tense-action>` — e.g. `<orders.order.created>`
- Version: <e.g. v1>
- Producer: <service that publishes it>

## Payload

```json
{
  "event_id": "<unique id — consumers deduplicate on this>",
  "event_name": "<event.name>",
  "occurred_at": "<ISO 8601 timestamp>",
  "payload": { "<field>": "<type — what it means>" }
}
```

## Consumers

| Consumer | What it does with this event |
| -------- | ---------------------------- |
| <Service> | <e.g. sends the confirmation email> |
| <Service> | <e.g. updates the search index> |

## Ordering and delivery guarantees

- Delivery: <e.g. at-least-once — consumers must be idempotent>
- Ordering: <e.g. per <entity id>, in the order produced; no global ordering>
- Duplicates: <how a consumer detects and ignores a redelivery>

## Change rules

<How the payload changes: new fields are added, never renamed; a breaking change ships as a new version, and the old version is kept until <date>.>
