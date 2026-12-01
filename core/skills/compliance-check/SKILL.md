---
name: compliance-check
description: "Check a feature against the rules it must meet: privacy, data handling and the project's own baselines; use it when a feature touches personal data or a regulated flow."
invoked-by: both
cost: high
---

## Purpose

A compliance check reads one feature against the rules it must meet — the privacy baseline, the security baseline, and the project's own rules — and proves each one with evidence. A rule assumed met is a rule unchecked. The check ends with each rule marked met or gapped, and every gap carrying its fix and its owner.

## Inputs

- The feature and its spec.
- The applicable rules: privacy baseline, security baseline, project rules.
- The evidence: code, config, logs, and the data flow for the feature.
- The compliance-engineer, who owns the verdict.

## Steps

1. List the rules that apply to this feature. A rule nobody listed is a rule nobody checked.
2. Check each rule with evidence from the code, the config, or the data flow — not from memory.
3. Check personal data handling end to end: what is collected, where it flows, how long it is kept, how it is deleted.
4. Check the project's own baselines the same way: changelog, versioning, rollback, and the release gate.
5. Write each gap with its fix and its owner. A gap with no owner is a gap that stays.
6. Give the verdict: met, or gapped with the list.

## Outputs

- A per-rule verdict with evidence.
- Gaps, each with a fix and an owner.
- A note on personal data handling for the feature.

## Automation

The check is executable, not only a reading. `python3
scripts/peak_security.py review --example <name>` runs the
checklist in `core/shield/compliance-checklist.md` (C1–C10) and
prints a pass, fail, or N/A per check with its evidence — Shield
scan, env documentation, threat-model completeness, data handling,
and the scripted pentest where the feature has a server. The
compliance-report template (`core/templates/compliance-report.md`)
records the run. A rule the script cannot check — a named regulation
such as GDPR, HIPAA, or PCI DSS — is recorded as a gap for the
compliance-engineer to own; the automation never claims a
regulation is met.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "We follow the rules in general." | General is not this feature; the check is per feature, per rule, with evidence. |
| "The rule does not really apply to us." | Then the check records why, with the reasoning — it does not skip the rule silently. |
| "The gap is small, so it can wait." | A small gap with no owner and no date is a gap that never closes. |

## Red flags

- A rule assumed met without evidence.
- Personal data with no retention or deletion story.
- A gap with no fix and no owner.
- A check done from memory instead of from the code.
- A rule skipped with no recorded reason.

## Golden run

- **Input:** a member signup feature touching personal data, plus the baselines and the data flow.
- **Expected output:** each applicable rule checked with evidence; the missing deletion story flagged as a gap with fix and owner; verdict gapped with the list.
- **Pass criteria:** every applicable rule checked with evidence, every gap has a fix and an owner, verdict matches the evidence.
- **Cost:** high — one feature read against every applicable rule.
- **Context:** ~914 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] Applicable rules listed.
- [ ] Each rule checked with evidence.
- [ ] Personal data handling checked end to end.
- [ ] Project baselines checked the same way.
- [ ] Every gap has a fix and an owner.
- [ ] Verdict written: met, or gapped with the list.
