---
name: data-anonymise
description: Anonymise or pseudonymise personal data for non-production use — what is replaced, what stays consistent, and the proof no real person remains; use it before any personal data leaves production for testing, demos, or analysis.
invoked-by: both
cost: low
---

## Purpose

A test database filled with real customer data is a breach waiting for a laptop to be stolen, and a demo with a real borrower's name on screen is a breach already happening. This skill anonymises or pseudonymises personal data for non-production use: what is replaced, what stays consistent so the data still works, and the proof that no real person remains in the copy.

Anonymise and pseudonymise are different promises, and the skill names which one it makes. Anonymised data cannot be linked back to a person, even with the key — the key does not exist. Pseudonymised data can be linked back with a mapping, so the mapping is itself protected data and the copy is still personal data. The choice is written down, with the reason, before any value is replaced.

The neighbours draw the boundary of this skill. data-export moves data out; an export of personal data must be anonymised first, and the export does not run until the anonymisation is proven. ai-privacy keeps personal data out of AI calls; anonymise scrubs data for non-production use, and the two protect different exits. data-retention deletes the row; anonymise keeps the shape without the person, for the data that must stay useful after the person is gone.

## Inputs

- The dataset to copy, and which fields in it are personal.
- The purpose of the copy: testing, demo, or analysis — and who will see it.
- The anonymisation choice: anonymise or pseudonymise, with the reason.
- A copy of production data to scrub — never the live database itself.

## Steps

1. List every personal field in the dataset: names, national ids, phone numbers, emails, addresses, account numbers, and anything that identifies a person alone or combined with the rest. A field missed here is a person left in the copy.
2. Choose anonymise or pseudonymise, and write the reason down. If the copy must never be linkable back, anonymise — no mapping is kept. If it must be linkable, pseudonymise — and the mapping is stored separately, access-controlled, and itself covered by the retention policy.
3. Decide the replacement for each field, and what stays consistent: names become plausible fake names, emails become fake addresses in a test domain, national ids become valid-format fake numbers, phone numbers become fake numbers in the same format. The same real person must map to the same fake value everywhere — a borrower whose name changes between two tables is a broken test and a leaking join.
4. Decide what is not replaced but removed: fields with no fake equivalent — free-text notes naming a person, photos, signatures — are blanked or dropped, not faked. A faked note that still reads like the real one is not anonymised.
5. Scrub the copy, never the live database: run the replacements on a copy, in a transaction the test can roll back, and keep the original untouched. The scrub script is versioned, so the same replacements run the same way next time.
6. Prove no real person remains: search the scrubbed copy for every real value — every real name, national id, phone number, and email from a sample of production rows — and confirm zero matches. Check the combinations too: a fake name attached to a real phone number is still a real person.
7. Prove the copy still works: the feature's tests pass against it, joins still join, and unique constraints still hold. A scrub that breaks every foreign key is a copy nobody can test with.
8. Record the proof with the copy: what was replaced, what was removed, the anonymise-or-pseudonymise choice, the zero-match check, and who may hold the copy. Hand it to the security lead before the copy is used.

## Outputs

- The anonymisation plan: every personal field, its replacement, and what stays consistent.
- The anonymise-or-pseudonymise choice, with its reason and the mapping's protection, if any.
- The scrubbed copy, with the scrub script versioned.
- The zero-match proof: no real value from the production sample appears in the copy.
- A handoff to the security lead, with the plan and the proof attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The test data is only used inside the team, real data is fine | Inside the team is still outside production — a laptop, a log, a screenshot all carry the data out, and the breach is the same |
| Faking names is enough, the rest is not identifying | A real phone number with a fake name is still a real person, and a combination of fields identifies what one field cannot |
| The mapping can live next to the copy, it is convenient | A mapping next to the copy turns pseudonymised data back into personal data for anyone who finds both — the mapping is protected separately |
| Spot-checking a few rows proves the scrub worked | A scrub that missed one field leaves a whole column of real people — the proof searches every real value, not a few rows |

## Red flags

- A personal field was missed from the list, or found in the copy after scrubbing.
- The same real person maps to different fake values in different tables.
- Free-text notes, photos, or signatures were left untouched.
- The scrub ran against the live database instead of a copy.
- The mapping sits beside the copy, or has no access control.
- The copy is in use with no zero-match proof recorded.

## Golden run

- **Input:** a copy of the lending database is needed for testing: 12,400 borrowers with real names, national ids, phone numbers, and emails, including borrower Amina Rahman (`b-1042`, national id `1985042212345`, phone `01712345678`).
- **Expected output:** an anonymisation plan replacing every personal field with consistent fake values, Amina becoming a fake name with a fake national id and a fake phone in the same format, free-text notes blanked, and a zero-match proof showing none of the 12,400 real names, ids, phones, or emails appear in the copy.
- **Pass criteria:** every personal field is replaced or removed, the same person maps to the same fake value in every table, the zero-match search finds no real value, and the feature's tests pass against the scrubbed copy.
- **Cost:** low — one plan, one scrub run, one proof, local only, no external calls.
- **Context:** ~1799 tokens to load the full skill; ~56 tokens descriptions-first.

## Done means

- [ ] Every personal field is listed, including combinations that identify a person.
- [ ] The anonymise-or-pseudonymise choice is written down with its reason.
- [ ] Every field has a replacement rule, and the same person maps to the same fake value everywhere.
- [ ] Fields with no fake equivalent are blanked or dropped, not faked.
- [ ] The scrub ran on a copy, never on the live database, and the script is versioned.
- [ ] The zero-match proof shows no real value from the production sample in the copy.
- [ ] The feature's tests pass against the scrubbed copy.
- [ ] The plan and the proof were handed to the security lead before the copy was used.
