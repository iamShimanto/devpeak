---
name: deploy-checklist
description: Write and run the deploy checklist for one service — the ordered steps a deploy must follow, with a gate at each step; use it before every deploy and whenever the deploy steps change.
invoked-by: both
cost: low
---

## Purpose

A checklist is the deploy written down before the pressure starts. Deploy-checklist turns the steps a deploy needs — gates, build, migrations, switch, live check, record — into an ordered list where each step has a named owner, a named proof, and a stop condition. A deploy run from memory skips a step on the worst day; a deploy run from a checklist skips nothing, because the list is the deploy.

The checklist is also the record. Every step gets marked with its result and the time it ran, so after the deploy anyone can read what happened, in what order, and what was proven. A deploy with no marked checklist is a deploy whose history is a guess.

## Inputs

- The service and its deploy target.
- The gates the deploy must pass, and what stops it.
- The steps the deploy needs, in the order they must run.
- The template in core/templates/deploy-checklist.md.

## Steps

1. Start from the deploy-checklist template and fill it in for this service: target, artefact, migrations, switch order, live check, and the record step.
2. Put a gate at each step that can fail: review green, tests green, Shield green, build green, migrations applied, live check green. Each gate names what stops the deploy.
3. Name the owner of each step — the agent or the person who runs it — so a step with no owner is a step nobody runs.
4. Run the checklist top to bottom during the deploy, marking each step with its result and the time it ran. A step that does not apply gets marked as such with a reason; it never gets silently skipped.
5. If a step fails, stop at that step and name the failure. The checklist does not continue past a failed gate — the rollback-plan skill takes over from there.
6. File the marked checklist with the release record, so the next deploy starts from what actually happened, not from what was planned.

## Outputs

- A deploy checklist for the service, filled in from the template, with gates and owners.
- A marked checklist from the deploy run, with every step's result and time.
- A record of any step that did not apply, with its reason.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The checklist is paperwork; experienced people do not need it." | Experience is what skips a step under pressure; the checklist is what catches the skip before it ships. |
| "This deploy is small, the checklist is overkill." | Small deploys cause the same outages; the checklist runs every time, and a small deploy finishes it quickly. |
| "A step that does not apply can just be left blank." | A blank step looks like a forgotten step; mark it not applicable with a reason, so the record is honest. |
| "We can write the checklist after the deploy." | A checklist written after the fact records what someone remembers; the checklist is written before, and marked during. |

## Red flags

- A step has no owner, or no proof that it ran.
- A gate is missing, so a failing step cannot stop the deploy.
- A step is blank instead of marked, or skipped without a reason.
- The checklist is written after the deploy instead of before it.
- The marked checklist is not filed with the release record.

## Golden run

- **Input:** a Node service with a health endpoint, one migration, and a deploy target.
- **Expected output:** a checklist from the template with gates, owners, and the switch order; a marked run of the checklist from a deploy, every step with a result and a time.
- **Pass criteria:** every step is marked, every gate is stated, no step is blank, and the marked checklist is filed with the release.
- **Cost:** low — checklist, marked run, filing.
- **Context:** ~1108 tokens to load the full skill; ~45 tokens descriptions-first.

## Done means

- [ ] The checklist covers gates, build, migrations, switch, live check, and record.
- [ ] Every step has a named owner and a named proof.
- [ ] Every step is marked with a result and a time, or marked not applicable with a reason.
- [ ] No step is blank, and no step was skipped silently.
- [ ] A failed step stops the deploy at that step.
- [ ] The marked checklist is filed with the release record.
- [ ] The checklist came from the template, and any change to the template is named.
