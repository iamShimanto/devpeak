# Security + compliance depth — threat models, pentests, compliance, signing

Phase 7 built PeakShield (the scanner) and the Security family of
skills. Phase 11 makes the depth executable: the three items held
from Phase 7 — penetration-test execution, compliance automation,
supply-chain signing — plus threat modelling you can run, all proven
against 12 worked examples in `examples/`. See Section 14 Phase 11
of the Grand Plan v6 for the design this implements, and
[SHIELD.md](SHIELD.md) for the scanner itself.

## The 12 worked examples

Each example is a small but real project — code plus a README that
says what it demonstrates and which studio skills and commands built
it, plus a THREAT-MODEL.md. Each one passes the Shield scan and the
security review. Nine have a Node server (stdlib only, no
dependencies); two are static pages; one is a mobile app whose
screens are written-only and whose logic is executed.

| Example | What it is | Security it demonstrates |
| --- | --- | --- |
| `saas-starter` | Login, orders, admin role, search | Session cookie flags, ownership, literal search |
| `api-only` | Todos CRUD | Ownership on read/change/remove, strict title validation |
| `landing-page` | Static page, quote form | No backend surface; text-only rendering of input |
| `ecommerce` | Products, checkout | Totals from server prices, never client prices |
| `realtime-chat` | Messages + SSE stream | Author-or-admin delete, text never markup |
| `ai-chatbot` | Knowledge-base chat | Refusal list, "I do not know", per-user history |
| `mobile-app` | Loans app | Offline queue, deep links, written-only screens |
| `blog-cms` | Posts, drafts, HTML home | Escaped rendering, drafts hidden from non-authors |
| `dashboard` | Role widgets, audit log | Billing widget admin-only, token in memory only |
| `marketplace` | Listings, purchase state machine | listed → reserved → sold; no double sale |
| `booking` | Time slots | No double booking; cancel frees the slot |
| `portfolio` | Static page, work list | No backend surface; no form, no input at all |

Run one example's tests (they boot the server on a test port):

```bash
cd examples/saas-starter
node --test test.js
```

## The review: `scripts/peak_security.py`

One tool, stdlib only, runs the whole depth. A secret value is
never printed back in any finding.

```bash
# One example: Shield scan + threat model + data handling + pentest
python3 scripts/peak_security.py review --example saas-starter

# All 12 examples, plus the studio-level signing check
python3 scripts/peak_security.py review-all

# The scripted pentest only (needs a PENTEST-TARGETS.json)
python3 scripts/peak_security.py pentest --example api-only

# Sign the skill + example tree, and verify it
python3 scripts/peak_security.py sign
python3 scripts/peak_security.py verify

# Prove the tool itself in a fresh temp dir
python3 scripts/peak_security.py self-test
```

### What a review checks (C1–C10)

The checklist is `core/shield/compliance-checklist.md`. Each check
is PASS, FAIL, or N/A with a reason — nothing is assumed met.

| Check | What it means |
| --- | --- |
| C1 shield-clean | PeakShield (project mode) and the studio-check hook report 0 BLOCK, 0 WARN over the example |
| C2 env-documented | Every environment key the code reads is listed in `.env.example` |
| C3 threat-model-complete | THREAT-MODEL.md has assets, actors, entry points, and a threats table where every row has a real mitigation or an accepted risk with an owner |
| C4 data-handling-documented | The README `## Data` section says what is held, how long, and how it is deleted |
| C5 auth-enforced | Protected routes refuse unauthenticated requests (scripted pentest) |
| C6 ownership-enforced | A user cannot read, change, or remove another user's resource (scripted pentest) |
| C7 input-safe | Injection-style probes neither crash the server nor leak (scripted pentest) |
| C8 headers-and-cookies | Security headers are present; session cookies are HttpOnly (scripted pentest) |
| C9 signing-verified | Studio-level: the signed tree matches the manifest (run by `review-all`, not per example) |
| C10 dependencies-audited | No dependencies, nothing to audit — the examples carry none by design |

What the checklist does **not** cover: no live external pentest (the
pentest is scripted checks against a local server); no
known-vulnerable-version audit (the examples carry no dependencies);
no named-regulation claim (no GDPR, HIPAA, or PCI statement — the
checklist is the studio's own baseline, not a regulation).

### The pentest, honestly

`pentest` boots the example's server on its manifest port and runs
scripted black-box checks from `PENTEST-TARGETS.json`: login, the
protected routes without a token and with a token, mutating routes
without a token, the ownership flow (create as one user, read or
change as another — must be 403 — then as the owner — must be 200),
one injection-style probe per example, and the security headers.
Every check prints PASS or FAIL with its evidence, and the command
exits 1 if any check fails.

It is scripted checks against a local server, from the example's own
manifest. It is **not** a live external penetration test, and it
does not replace one — book an external test (with `pentest-prep`)
before a real launch. The examples are the proof that the scripted
checks catch real holes: the self-test plants a secret, an
over-broad workflow permission, and an auth-disabled server, and
the review fails on each one.

## Threat modelling, executable

A threat model is `THREAT-MODEL.md` in the example (or the project):

```markdown
# Threat model: <name>

## Assets
## Actors
## Entry points
## Threats

| Threat | Mitigation | Accepted risk |
```

The `## Threats` table is what the review parses: every row needs
a real mitigation, or an accepted risk containing `owner:`. A dash,
"none", or an empty cell counts as no mitigation and fails C3. The
template is `core/templates/threat-model.md`; the skill is
`threat-model`, chained from `/security-review`.

## Compliance automation

`compliance-check` is no longer a manual read-through. The skill now
points at the checklist and the review: run
`python3 scripts/peak_security.py review --example <path>` and the
C1–C10 result is the evidence. The report template is
`core/templates/compliance-report.md`. The `/compliance` command
chains the automated review (via `agent:shield-engineer`) after the
manual checks.

## Supply-chain signing

`sign` writes a hash manifest (`core/shield/SIGNATURES.json`) over
every skill file and every example file; `verify` re-hashes the tree
and fails on any missing, changed, or extra file. It is an integrity
manifest, not a cryptographic signature with a private key — the
file says so. The skill is `supply-chain-sign`, chained from
`/deps` after the dependency audit, and `verify` runs in CI on every
tag (the release gate). **Re-run `sign` after any skill or example
change, before the release** — otherwise `verify` fails on the
changed files, which is the point.

The record template is `core/templates/supply-chain-record.md`.

## How to run a security review on your own project

1. Scan it with PeakShield:
   `python3 scripts/peak_shield.py --project <path>` — fix every
   BLOCK, or write a dated, owned exception for it.
2. Write a `THREAT-MODEL.md` (assets, actors, entry points,
   threats with mitigations or owned accepted risks) — use
   `core/templates/threat-model.md`.
3. Write the README `## Data` section: what is held, how long,
   how it is deleted.
4. List every environment key the code reads in `.env.example`.
5. Run the review shape from the examples: if the project is a
   server, write a `PENTEST-TARGETS.json` (login, protected,
   mutating, ownership, probes, headers) and run
   `python3 scripts/peak_security.py pentest --example <path>`.
6. Sign what you ship: `sign` after the change, `verify` before
   the release.

Or start from a command: `/shield` runs the scan plus the full
review, `/pentest-prep` prepares and then runs the scripted pentest,
`/compliance` runs the automated review, `/deps` audits and then
signs, `/security-review` reviews one change against its threat
model.

## Commands wired

| Command | Depth step |
| --- | --- |
| `/pentest-prep` | `skill:pentest-run` — runs the scripted pentest after the test pack |
| `/compliance` | `agent:shield-engineer` — runs the automated review as the evidence |
| `/shield` | `agent:security-auditor` — runs the full security review (`review-all` or `review --example`) |
| `/deps` | `skill:supply-chain-sign` — signs the tree after the audit; `verify` must pass before the release |
| `/security-review` | `skill:threat-model` — the change must hold against its threat model |

## Honest limits

- No live harness run: the skills and the review are validated
  statically and by the scripted checks; a live run in Claude Code,
  Codex, or Antigravity still needs a real harness.
- No real cluster or device: the pentest runs against a local
  server on 127.0.0.1; the mobile-app screens are written-only
  (no React Native toolchain on this machine) — only the offline
  queue and deep-link logic are executed.
- The scanner's hidden-instruction detection matches phrases as
  whole units (word boundaries, flexible whitespace): ordinary prose
  containing a listed word inside another word — "disregarded",
  "nowadays", "jailbreaking" — no longer flags. A listed word
  standing on its own in ordinary prose still flags; context
  matching is the remaining hardening item. The secret check flags
  any `*_KEY` / `*_TOKEN` name next to a secret-shaped value
  (placeholders and short values never flag); a public key under
  such a name is treated as a secret.
- `studio-help` is over the 2,000-token full-skill budget (14,774
  tokens) because it lists the whole roster. The prune owns the fix.
