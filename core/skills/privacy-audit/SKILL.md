---
name: privacy-audit
description: "Audit personal data handling: collection, flow, storage, retention, and deletion; use it when a feature touches personal data."
invoked-by: both
cost: high
---

## Purpose

A privacy audit traces every personal-data field through one feature: where it is collected, where it flows, where it is stored, how long it is kept, and how it is deleted. A field collected with no use is a liability; a deletion that leaves copies is not a deletion. The audit ends with each field's full story, and a gap where the story is missing.

## Inputs

- The feature and its spec.
- The data model: every personal-data field, and why it exists.
- The data flow: collection, storage, sharing, retention, deletion.
- The privacy baseline and the project's own rules.

## Steps

1. List every personal-data field the feature touches, with why each one exists. A field with no reason is a finding.
2. Trace each field's flow: collection, storage, sharing, and every system it passes through.
3. Check collection is minimal: nothing collected that the feature does not use.
4. Check storage and retention: where it sits, how long, and what deletes it on schedule.
5. Check deletion: a deletion request must remove the field everywhere it lives, including copies — and the audit says how.
6. Check sharing: every third party named in the flow, with what it receives and why.
7. Write each gap with its fix and its owner.

## Outputs

- Every personal-data field with its full story: collected, flowed, stored, kept, deleted.
- Gaps, each with a fix and an owner.
- A sharing list: every third party, what it receives, why.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The data is only used internally." | Internal use still needs a story: where it sits, how long, how it is deleted. |
| "Users expect us to keep it." | Expectation is not a retention policy; the audit writes the policy down. |
| "Deletion is the user's problem." | Deletion is the project's promise; the audit checks whether the promise works. |

## Red flags

- A field collected with no use.
- Retention with no limit.
- A deletion that leaves copies.
- Data shared with a third party not named in the flow.
- Consent assumed, never recorded.

## Golden run

- **Input:** a member signup feature: name, email, phone, and a phone number nobody uses; deletion that leaves the analytics copy.
- **Expected output:** the unused phone field flagged, the analytics copy flagged as a deletion gap, the rest traced end to end with retention and deletion stories.
- **Pass criteria:** every field traced end to end, every gap has a fix and an owner, sharing fully named.
- **Cost:** high — one full data-flow trace.
- **Context:** ~775 tokens to load the full skill; ~31 tokens descriptions-first.

## Done means

- [ ] Every personal-data field listed with its reason.
- [ ] Every field traced: collection, flow, storage, sharing.
- [ ] Collection checked minimal.
- [ ] Retention and deletion checked, copies included.
- [ ] Sharing named: every third party, what, why.
- [ ] Every gap has a fix and an owner.
