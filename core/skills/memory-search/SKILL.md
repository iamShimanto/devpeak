---
name: memory-search
description: Search Peak Memory before planning — sessions, project facts, and approved instincts, ranked — so the same mistake is not made twice; use it at the start of any plan or build, and whenever a decision is about to be re-made.
invoked-by: model
cost: low
---

## Purpose

Every plan starts with the same question: what do we already know about
this? Without an answer, the plan re-decides the stack, re-argues the
trade-offs, and re-makes the mistakes — all of which are already written
down in `.devpeak/memory/`. This skill asks memory first, and hands the
plan what applies: the live instincts, the facts that govern the work, and
the past incidents that rhyme with it.

Search returns ranked hits, not a dump. An exact phrase in an instinct
rule outranks a passing mention in an old session, and an approved
instinct outranks a session record — a live rule beats a record of what
happened once. Every hit cites the file and the line it came from, so the
plan can be checked.

Pending instincts are never returned as rules. Pending means "not decided
yet", and a plan built on an undecided rule is built on a guess.

## Inputs

- The work about to start: the goal, the area (one tag where it has one),
  and the keywords that describe it.
- The memory directory (`.devpeak/memory/`). If it does not exist, there
  is nothing to search — say so plainly instead of inventing an answer.
- The search-result template (`core/templates/memory-search-result.md`).

## Steps

1. Run the search with `scripts/peak_memory.py search <keywords>`
   (optionally `--tag <tag>` to narrow by area). The script ranks hits:
   phrase in a rule or fact title first, then keyword in a rule or fact
   title, then decisions and lessons in sessions, then anywhere else.
2. Read the top hits, not just their titles: a fact that contradicts the
   planned approach matters more than five facts that agree with it.
3. Sort what applies into three lists: live instincts that constrain the
   plan; facts that govern it; past incidents that rhyme with it. Leave
   out hits that do not apply — a search result is not a reading list.
4. If an approved instinct would be broken by the planned approach, say
   so out loud before planning starts, and wait for the user's word. An
   instinct broken silently is a rule the studio pretends to follow.
5. If memory contradicts itself — an old fact against a newer instinct —
   raise it. The newer decision usually stands, but the user decides, not
   the search.
6. Hand the three lists to the planner with their citations, and record
   the search in the session log so the next session can see what was
   already known.

## Outputs

- The ranked hits that apply, with file and line citations, in the three
  lists: live instincts, governing facts, rhyming incidents.
- A note when memory is empty or silent on the work — "nothing recorded"
  is an answer, and it is better than an invented one.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I already know this project." | The session does not know what you know — it has no memory of past chats, only of the files. Search is how it learns. |
| "I'll search after I've planned." | A plan written before the search is a plan that re-decides what memory already decided — the search then only finds the conflicts. |
| "The search returned a lot — I'll use all of it." | A dump is not a result. Hits that do not apply are noise, and a plan built on noise is a plan that follows nothing. |
| "A pending instinct looks right, I'll follow it." | Pending means undecided. Following it as a rule is deciding on the user's behalf. |

## Red flags

- Planning started without a memory search.
- A pending instinct treated as a live rule.
- An approved instinct broken without being raised.
- Search results handed over without citations.
- "Nothing recorded" reported when the memory directory was never
  checked.

## Golden run

- **Input:** a plan to deploy a loans feature, with memory holding an
  approved instinct ("deploys only via git pull"), a fact (PostgreSQL 16,
  no other database), and a past incident (hand copy served the old build).
- **Expected output:** the search for "deploy" returns the instinct first,
  then the incident, then the fact; the plan cites all three, uses git
  pull, and does not propose a hand copy.
- **Pass criteria:** the instinct outranks the session record, every hit
  cites its file and line, the plan follows the instinct, and no pending
  instinct was returned as a rule.
- **Cost:** low — one search, three lists, cited.
- **Context:** ~1274 tokens to load the full skill; ~55 tokens descriptions-first.

## Done means

- [ ] Memory was searched before planning started.
- [ ] Live instincts, governing facts, and rhyming incidents are listed separately.
- [ ] Every hit cites its file and line.
- [ ] An instinct the plan would break was raised before planning.
- [ ] No pending instinct was treated as a rule.
- [ ] The search is recorded in the session log.
- [ ] "Nothing recorded" was reported only after the directory was checked.
