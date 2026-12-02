# Head-to-head: DevPeak vs the rivals

Checked: 1 December 2026. Star counts are live from the GitHub API on
that date; roster counts for the rivals are from their live READMEs
on the same date (see the research report for the full notes:
`research_notes/devpeak-related-projects-research-20261201-0440/` —
that directory lives outside this repo, in the builder's workspace).

The plan (§16, row 5) asks for this table to be published and kept
current: DevPeak vs ECC and the Game Studios lineage, on development
depth, parity, install time, and proof per skill. It is a comparison,
not a victory lap — DevPeak loses rows below, and the losses are
printed next to the wins.

## The table

| | DevPeak v1.0.0 | ECC 2.2.3 | Claude Code Game Studios | Antigravity port (aziib) |
| --- | --- | --- | --- | --- |
| Domain | Software development | Performance optimisation for coding agents | Game development | Game development (Antigravity) |
| Agents / skills / commands / rules | 110 / 316 / 110 / 35 | 72 / 328 / 99 / — | 49 / 75 / — / 14 | 49 / 78 / — / 15 |
| Templates | 180 | — | 62 | — |
| Stars (1 Dec 2026) | 0 | 314,005 | 41,645 | 27 |
| Licence | MIT | MIT (Pro tier $19/seat/mo) | MIT | README claims MIT; licence field reads NOASSERTION |
| Harnesses | Claude Code, Codex, Antigravity, Gemini CLI, Qoder, Kimi Code CLI, Zed, VS Code / GitHub Copilot, Qwen Code CLI, Trae, Kiro, CodeBuddy, Grok, OpenClaw, Pi, Adal, Hermes, Cursor, OpenCode | Claude Code, Codex, Kimi Code native; 14+ adapters | Claude Code (+ template) | Google Antigravity / Gemini |
| Parity | One core, generated views; 5,372/5,372 simulated parity cells (live golden runs: Gemini on the real model, Kimi via LLMSwitch; Codex loop complete, fix loop 16/16 PASS; Qwen loop complete, release NOT green — review NEEDS CHANGES; Zed golden run blocked — no model configured; VS Code golden run blocked — no VS Code / Copilot CLI on the build machine; Trae golden run blocked — IDE not installed, no individual-plan headless path; Kiro loop complete, release NOT green — review NEEDS CHANGES; CodeBuddy golden run blocked — CLI not installed, no third-party model path proved; Grok golden run blocked — CLI installed, sign-in missing, no third-party model path proved; OpenClaw golden run blocked — not installed, no third-party model path proved; Pi golden run blocked — not installed, no third-party model path proved; Adal golden run blocked — not installed, no third-party model path proved; Hermes golden run blocked — not installed, no third-party model path proved) | Capability-limited adapters by its own description — Antigravity is experimental, rules copied by hand | Claude Code native | Hooks, model pins, tool restrictions and per-agent effort do not survive the move — documented as loss |
| Install | Clone + copy the view (<1 s per harness after a 3.2 s local clone; full gate 83.3 s — see `docs/FRESH-INSTALL.md`) | `npx ecc-universal@2.2.3 setup` guided installer; profiles (minimal/core/full) | Clone a whole project scaffold — does not compose with an existing codebase | Clone; 2 commits, already one upstream version behind |
| Proof per skill | Golden run per skill, published matrix (`docs/EVAL-REPORT.md`); 1,504 studio tests, 1,503 passing (the fresh-install record test awaits the post-commit fresh-install run) | No per-skill evidence found — quality asserted by catalogue size and release process | `studio-tests/` with per-category rubrics and behavioural specs — framework testing, not per-skill evidence against a fixed task | Specs carried over as reference fixtures, not re-run; README invites issue reports for Gemini differences |
| Cost honesty | Token + time cost per skill per harness in the matrix; removal log published (0 removals) | Not published per skill | Not published per skill | Not published per skill |
| Install + first win measured | Install measured (above); first win proved by the Phase 12 stranger test, not timed live | Not measured here | Not measured here | Not measured here |

## What the table says

- **Scale is not the differentiator.** ECC already ships more skills
  (328) than DevPeak's whole plan (320), and DevPeak v1.0.0 ships
  191 — 196 of 320 counting Team views as commands (see
  `docs/COVERAGE.md`). Superpowers (331,232 stars, 15 skills) and
  mattpocock/skills (336,732 stars, ~27 skills) win on methodology
  with a fraction of the catalogue. DevPeak does not win on count,
  and does not claim to.
- **Parity is the differentiator — still unproven live.** No rival
  publishes a per-skill × harness pass/fail matrix. DevPeak is the
  only one that does — but its cells are simulated parity checks,
  not live harness runs. The claim becomes real when the matrix is
  run through real harnesses (needs a logged-in Codex CLI and
  Claude/Antigravity CLIs, none of which exist on the build
  machine; Gemini CLI ran its golden run there on the real model
  (API key, 2026-12-01); Qoder CLI is installed there, 1.1.103, but not
  logged in; Kimi Code CLI ran its golden run there via LLMSwitch +
  Step-5-Preview (2026-12-01) — harness mechanics proved, not the
  Kimi model; Codex CLI ran its golden run there logged in
  (2026-12-02, loop complete, release BLOCKED by the review); Zed
  1.30.2 is installed there and runs headless under Xvfb, but no
  model is configured — its golden run is blocked on a Zed plan
  or an Anthropic key; VS Code and the Copilot CLI are not installed there
  at all, and the VS Code golden run also needs a GitHub login
  with a Copilot subscription).
- **Proof per skill is the second differentiator.** Every DevPeak
  skill carries a golden run with pass criteria and a recorded cost.
  ECC asserts quality by catalogue size; Game Studios tests its
  framework, not each skill against a fixed task.
- **Adoption is the row DevPeak loses outright.** Zero stars, zero
  forks, zero external issues — against rivals with hundreds of
  thousands of stars. That row turns green last, over months, and
  cannot be rushed or faked. The honest sentence at v1.0.0 is
  "DevPeak is built and proven to the world-best standard", not
  "DevPeak is the best".

## How this stays current

Re-check the star counts and the rivals' roster counts before every
release, and update this file in the same step — a stale comparison
is worse than none. DevPeak's own row is generated from the repo:
the counts come from `docs/COVERAGE.md`, the parity cells from
`docs/EVAL-REPORT.md`, the install timings from
`docs/FRESH-INSTALL.md`. If any of those three moves, this table
moves with it.
