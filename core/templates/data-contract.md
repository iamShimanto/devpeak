<!--
When to use: when a dataset or event stream is shared between teams or services — one contract per dataset, stating its fields, ownership, and change rules.
When not to use: do not use it for an internal table nobody else reads; that schema lives in the spec. This is for data with consumers outside its owner.
-->

# Data contract — <Dataset or stream name>

<One or two sentences: what this data is, who produces it, and who consumes it.>

## Owner

- Owner: <team or person>
- Contact: <where to ask questions or report problems>
- Source system: <e.g. the orders service database, the <topic> event stream>

## Fields

| Field | Type | Required | Meaning |
| ----- | ---- | -------- | ------- |
| `<field>` | <e.g. string, integer, timestamp> | <yes / no> | <what it means, and its format> |
| `<field>` | <…> | <…> | <…> |

## Quality promises

- <Promise 1 — e.g. no nulls in required fields; duplicates are removed before publish>
- <Promise 2 — e.g. data is at most <N> minutes stale>

## Change rules

<How fields change: new fields are added, never renamed; removing a field needs <notice period> and a version bump; breaking changes are announced to all consumers first.>

## Retention and privacy

- Kept for: <e.g. 90 days, then deleted>
- Personal data: <which fields are personal, and how they are handled>
