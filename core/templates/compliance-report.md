<!--
When to use: when a feature's compliance check finishes — copy this report and fill it in from the automated checklist run.
When not to use: as a substitute for running the checklist (`peak_security.py review`) — the report records the run, it does not replace it.
-->

# Compliance report: <feature>

## Rules checked

Run `python3 scripts/peak_security.py review --example <name>` and copy
the checklist results below. The checklist is
`core/shield/compliance-checklist.md`.

| Check | Result | Evidence |
| --- | --- | --- |
| C1 shield-clean | pass / fail | <Shield + studio-check output> |
| C2 env-documented | pass / fail | <Keys read and where they are documented> |
| C3 threat-model-complete | pass / fail | <Threat model file, threats counted> |
| C4 data-handling-documented | pass / fail | <README ## Data section> |
| C5 auth-enforced | pass / fail / N/A | <Pentest unauth + login checks> |
| C6 ownership-enforced | pass / fail / N/A | <Pentest ownership checks> |
| C7 input-safe | pass / fail / N/A | <Pentest probe checks> |
| C8 headers-and-cookies | pass / fail / N/A | <Pentest header + cookie checks> |
| C9 signing-verified | pass / fail | <Manifest verify output — studio-level> |
| C10 dependencies-audited | pass / fail | <Dependencies, or "none"> |

## Gaps

- <Each gap with its fix and its owner — or "none". A gap with no owner is a gap that stays.>

## Personal data

- Collected: <what, and why>.
- Kept: <how long>.
- Deleted: <how, and who can ask for it>.

## Verdict

- Met / Gapped — <one sentence giving the reason>.
- A named regulation the project must meet (GDPR, HIPAA, PCI DSS) is
  recorded here as a gap for the compliance-engineer to own — this
  report never claims a regulation is met.
