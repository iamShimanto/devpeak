# Privacy baseline

Privacy is a design choice, not a legal disclaimer added at the end. Collect as little as possible, keep what you collect safe, and give it back or delete it when asked.

## Collect as little as possible

- Collect only the personal data the feature actually needs to work. If a field is not needed, do not ask for it.
- Why: data you never collect cannot leak, cannot be misused, and cannot be requested by anyone. The safest record is the one that does not exist.
- Every field that holds personal data has a stated reason in the code or the spec: why it is collected, and how long it is kept.

## Never in logs, analytics, or memory

- Personal data never goes into logs, analytics events, error reports, or the agent's memory files. Names, emails, addresses, and phone numbers stay out of all of them.
- Why: logs and analytics are copied, kept for months, and read by people who should never see that data. A name in a log line is a privacy failure that lives in every backup.
- When an event needs a user identifier, use an opaque id, never an email address or a name.

## Deletion on request

- A user can ask for their data to be deleted, and the deletion actually happens: the record, its related rows, its cached copies, and its backups on their normal cycle.
- Why: a delete button that only hides the record is a lie. The request means gone, not invisible.
- Deletion is tested like any other feature. An untested delete path is the one that fails the first time a real person uses it.
- Personal data is never used to train a model, shared with a third party, or sold, without the person's clear consent. No consent, no use.
