# Instinct schema

One instinct, one file, in `.devpeak/memory/instincts/<status>/`. The file
is Markdown with a frontmatter block followed by the rule, the evidence,
and the decision. The user can open, edit, or delete any of it.

```markdown
---
id: inst-20261201-001
rule: "This project deploys only via git pull on the server."
status: approved
proposed-by: memory-keeper
proposed-date: 2026-12-01
decided-by: user
decided-date: 2026-12-01
applies-to: deploy
supersedes: ~
---
```

## Required fields

| Field | Meaning | Rules |
| --- | --- | --- |
| `id` | The instinct's identity | `inst-YYYYMMDD-nnn`, unique across all three status folders. The id never changes, even when the instinct moves from pending to approved. |
| `rule` | The behaviour rule, in one sentence | Testable: a reader can tell whether a plan follows it or breaks it. "Be careful with deploys" fails this — it has no testable behaviour. |
| `evidence` | The correction it came from | A session file, a file path, or a dated note. An instinct without evidence is a preference stated as a rule; it is not approved. |
| `status` | Where the instinct stands | One of `pending`, `approved`, `rejected`. The folder matches the status: a file in `approved/` with `status: pending` is a broken instinct. |
| `proposed-by` | Who proposed it | An agent name (usually `memory-keeper`) or `user`. |
| `proposed-date` | When it was proposed | `YYYY-MM-DD`. |
| `decided-by` | Who decided it | `user` when approved or rejected; `~` while pending. Only the user decides — no agent approves its own instinct. |
| `decided-date` | When it was decided | `YYYY-MM-DD` once decided; `~` while pending. |
| `applies-to` | What the rule governs | One short tag: `deploy`, `auth`, `testing`, `database`, `api`, `frontend`, or a stack name. One tag, not a list — a rule that applies to everything applies to nothing. |
| `supersedes` | The instinct this replaces, if any | An instinct id, or `~` when none. A superseded instinct moves to `rejected/` with the reason "superseded by <id>". |

## Body

After the frontmatter, the file carries three short sections:

```markdown
## Rule

<the rule, in one sentence — the same text as the frontmatter `rule`>

## Evidence

<the correction it came from: what happened, where, when — with a
session-file or file-path reference>

## Decision

<while pending: "Awaiting the user's approval."
once decided: who decided, when, and why — one or two sentences>
```

## Status rules

- **pending** — proposed, not a rule. It changes no behaviour, and memory
  search never returns it as a rule. It waits in `instincts/pending/`.
- **approved** — a live rule. It lives in `instincts/approved/`, agents
  read it before planning, and a plan that breaks it must say so.
- **rejected** — decided against, kept with its reason in
  `instincts/rejected/`. The record stops the studio proposing the same
  rule again. A rejected instinct is never silently deleted.

## Worked example

See `core/memory/examples/approved-instinct-example.md` for a complete
approved instinct file, and `core/templates/instinct.md` for the blank
template the instinct-create skill writes from.
