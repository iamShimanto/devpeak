# Peak Memory format

Peak Memory is the studio's memory, kept as plain files in the user's own
project — never a hosted backend, never a hidden store. Four layers, one
directory:

```text
.devpeak/memory/
  sessions/2026-12-01-loans-feature.md   # one file per session
  facts.md                                # durable project facts
  instincts/pending/inst-20261201-001.md  # proposed, awaiting the user
  instincts/approved/inst-20261201-001.md # approved: live behaviour rules
  instincts/rejected/inst-20261201-002.md # rejected, kept for the record
```

The studio reads memory before it plans, and writes memory at the end of
a session. A second session that reads the first session's memory does not
repeat the first session's mistake — that is the whole point, and the proof
for this system.

## Layout

- `sessions/` — one file per session, named
  `YYYY-MM-DD-<slug>.md`, from the session-summary template
  (`core/templates/session-summary.md`). A session file is a record, not a
  plan: it says what happened, what was decided, what changed, what the
  tests said, and what is still open.
- `facts.md` — durable facts about the project, from the project-memory
  template (`core/templates/project-memory.md`): stack choices, conventions,
  past incidents. One fact per entry, each with its reason and its date. A
  fact without a reason is a rumour; it gets corrected or deleted, not kept.
- `instincts/pending/` — instincts the studio proposed from a correction.
  Nothing here is a rule yet. A pending instinct changes no behaviour.
- `instincts/approved/` — instincts the user approved. Approved instincts
  are live: agents read them before planning, and a plan that contradicts
  one must say so and get the user's word first.
- `instincts/rejected/` — instincts the user rejected, kept with their
  reason. A rejected instinct is not deleted silently: the record stops the
  studio proposing the same rule again next week.

## Sessions

A session summary records, in order: the goal and whether it was reached;
the decisions and why; the files changed; the tests run and their result;
the open risks with owners; the lessons worth keeping. The summary is
written at the end of the session, from the session log, not from memory —
a summary written from memory invents details. See the session-summary
skill and `core/templates/session-summary.md`.

A handover is a session summary written for the *next* session instead of
the record: goal, state, next steps, open risks. It answers "where do I
pick this up" in one read. See the session-handover skill and
`core/templates/handover.md`.

## Facts

A project fact is one durable statement: a stack choice, a convention, a
past incident. Each entry carries its reason and the date it was recorded.
Facts are corrected in place with a new date and the reason for the change
— the old wording is not silently rewritten, because a later reader needs
to know what changed and why. A fact that is no longer true is deleted in
the same conversation it is found in; a wrong fact that stays is a wrong
decision made again later. See the project-memory skill and
`core/templates/project-memory.md`.

Incidents get their own form: what broke, what the cause was, what fixed
it, and what now prevents it. An incident remembered as a fact is an
incident that does not repeat. See `core/templates/incident-memory.md`.

## Instincts

An instinct is a small, reviewable behaviour rule learned from a
correction — for example "this project deploys only via git pull". The full
schema is `core/memory/instinct-schema.md`: every instinct file carries an
id (`inst-YYYYMMDD-nnn`), the rule in one sentence, the evidence (the
correction it came from, with a file or session reference), who proposed
it and when, its status, and — once decided — who decided and when.

Lifecycle, with no shortcuts:

```text
correction -> proposed (pending/) -> user approves | edits | rejects
                                        |                 |
                                   approved/          rejected/
                                   (live rule)      (kept, with reason)
```

- **Proposed, never imposed.** The studio proposes; only the user
  approves. Nothing becomes an instinct without a recorded user approval.
- **One rule, one file.** An instinct that needs "and" twice is two
  instincts. A vague instinct ("be careful with deploys") is not an
  instinct — it has no testable behaviour, so it cannot be followed.
- **Approved instincts are read before planning.** A plan that would break
  an approved instinct says so out loud and waits for the user's word.
- **Pruned, not hoarded.** Instincts go stale when the project changes.
  The instinct-prune skill reviews them on a schedule and proposes
  removals; removal, like approval, is the user's call.

## Search

Memory search is keyword search over sessions, facts, and approved
instincts — ranked, not dumped. Ranking, highest first:

1. An exact phrase match in an instinct rule or a fact title.
2. A keyword match in an instinct rule or a fact title.
3. A keyword match in a session summary's decisions or lessons.
4. A keyword match anywhere else in a session file.

Approved instincts outrank sessions: a live rule beats a record of what
happened once. Results cite the file and the line they came from, so the
reader can check them. Search never returns a pending instinct as a rule —
pending means "not decided yet", and a plan built on an undecided rule is
built on a guess. See the memory-search skill and
`core/templates/memory-search-result.md`.

## Guardrails

The memory-etiquette rule is always on, and the format enforces it:

- **No secrets, ever.** No credentials, passwords, API keys, or tokens in
  any memory file. The hook (`core/hooks/studio-check.py`, check 24)
  blocks a write that puts a secret in a memory file, and
  `scripts/peak_memory.py` refuses it too — two gates, not one.
- **No personal data.** No names of other people beyond what the work
  needs, no addresses, phone numbers, health or financial details. If a
  secret or personal detail appears in a conversation, it stays in that
  conversation; it is not copied into any memory file.
- **Readable files, on the user's machine.** Every instinct is a readable
  file the user can open, edit, or delete. Memory never leaves the user's
  machine: it is not sent to any service, shared with any third party, or
  used to train any model.
- **Wrong memory is fixed or deleted in the same conversation it is
  found.** A wrong memory that stays is a wrong decision made again later.
