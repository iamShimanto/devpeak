---
name: studio-help
description: Show what DevPeak can do — list every skill, agent, and rule grouped by job, and say what to do next; use it when someone asks what the studio offers or where to start.
invoked-by: user
cost: low
---

## Purpose

Answer the question "what can this studio do for me?" with the real roster, not a sales pitch. A new user should be able to read this once and know which skill to reach for, who does the work, and what the rules are. If the roster changes, this skill changes with it — it must never list a skill or agent that does not exist.

## Inputs

- Nothing the user needs to provide. The roster below is the source of truth for the MVP.
- If the user already has a project, note where they are in the flow (no brief yet, brief done, spec in progress, building, reviewing, releasing) so the "what next" line points at the right skill.

## Steps

1. Confirm which stage the user is at, if they have a project already. A first-time user starts at start; everyone else picks up where they left off.
2. Present the skills grouped by job, exactly as listed below. Do not add, rename, or invent entries.
3. Present the agents and the rules the same way — the same names, no extras.
4. Recommend one next step based on the user's stage, and name the skill that does it.
5. If the user asks for something the MVP does not cover yet, say so plainly and point at the closest skill that does exist, rather than pretending the gap is covered.

## Outputs

- The MVP roster, grouped by job, as shown below.
- One recommended next step, named explicitly.

### Skills — grouped by job

**Start and plan**

- start — guided onboarding: goal, stack, constraints, then a project brief.
- studio-help — this skill: what the studio offers and what to do next.
- project-brief — turn a goal into a one-page brief.
- spec-writer — turn an approved brief into a buildable spec.

**Build**

- crud-module — build one CRUD module: route, service, repository, schema, test.
- build-page — build one Next.js page from the spec.

**Quality**

- code-review — review a change before merge, with a verdict.

**Ship**

- release — prepare a release: checklist, changelog, PR description, version bump.

### Agents — the MVP team

- producer — turns goals into briefs, milestones, tasks, and status.
- technical-director — owns the spec, architecture, and technical risk.
- backend-developer — builds API routes, services, and database access.
- frontend-developer — builds pages, components, forms, and state.
- code-reviewer — reviews changes for correctness, security basics, readability, and test coverage.

### Rules — always on

- coding-standards — naming, structure, and module boundaries.
- test-standards — what must be tested before a change counts as done.
- security-baseline — secrets, auth, input handling, and dependencies.
- git-workflow — branches, commits, and no force-push to main.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll list the skills from memory." | Memory drifts from the roster; a skill listed that does not exist sends the user down a dead end. |
| "The user just wants a summary, the roster can be approximate." | An approximate roster is a wrong map — the next step it recommends may not exist. |
| "I don't need to ask their stage." | The right next step depends on where they are; without it, the recommendation is a guess. |
| "I'll add the new skill I think should exist." | Invented entries promise work the studio cannot do yet. |

## Red flags

- A skill, agent, or rule is listed that is not in core/.
- The roster is a wall of names with no grouping by job.
- The recommended next step names no skill, or names one that does not fit the user's stage.
- A gap in the MVP is glossed over instead of named.
- The user leaves not knowing what to do next.

## Golden run

- **Input:** a first-time user asks, "What can this studio do?"
- **Expected output:** the 18 skills, 13 agents, and 7 rules grouped by job exactly as listed, plus one next step: run start.
- **Pass criteria:** every name matches core/, the next step names one skill, and nothing is invented.
- **Cost:** low — a single read of the roster and one recommendation.

## Done means

- [ ] The user has seen all 8 MVP skills, grouped by job, with no missing or invented entries.
- [ ] The user has seen all 5 MVP agents and all 4 MVP rules by name.
- [ ] The recommended next step names one skill and matches the user's current stage.
- [ ] Anything the MVP does not cover was named as missing, not glossed over.
