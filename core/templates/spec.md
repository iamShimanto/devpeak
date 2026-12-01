<!--
When to use: after the project brief is approved, before building starts — one spec per milestone.
When not to use: before the brief exists; for a one-line fix or a change too small to need a data model or API contract.
-->

# Spec: <Milestone or feature name>

Brief: <link or path to the approved brief, e.g. design/project-brief.md>
Status: Draft / Approved
Owner: <technical-director>

## Summary

<What this milestone builds, in two or three sentences. What it is, and what it is not.>

## Data model

### <Entity>

| Field | Type | Notes |
| ----- | ---- | ----- |
| id | <type> | <primary key, how it is generated> |
| <field> | <type> | <required? validation? default?> |

Relationships: <how this entity relates to the others — one-to-many, many-to-many, or none.>

<!-- Repeat the table for each entity. Only model what this milestone needs; note deferred entities below instead of designing them. -->

Deferred: <entities this milestone does not need yet.>

## API contract

### <Action, e.g. Create <Feature>>

- Route: `<METHOD> /api/<resource>`
- Input: <fields, types, which are required>
- Output: <shape of the success response, with status code>
- Errors: <each error case with its status code — e.g. validation failed (400), not found (404)>

<!-- Repeat for each action. Every action the milestone needs gets an entry; no action without its errors listed. -->

## Tasks

In build order — one module or one page per task:

1. <Task — e.g. Build the <Feature> module (route + service + repository + schema + test).>
2. <Task>
3. <Task>

## Risks

| Risk | Mitigation |
| ---- | ---------- |
| <What is most likely to fail or be wrong> | <One concrete action: a spike, a fallback, or a question for the user> |

## Open questions

- <Question> — Owner: <name>, by: <date>

## Done-checklist

- [ ] <Each task above is built, tested, and reviewed.>
- [ ] <Tests pass: name the suites that must be green.>
- [ ] <The code review verdict is APPROVED.>
- [ ] <The built feature matches this spec — anything that drifted is noted here.>
