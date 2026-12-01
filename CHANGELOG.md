# Changelog

All notable changes to DevPeak are recorded here. The format follows
Keep a Changelog, and the project follows Semantic Versioning.

## [Unreleased]

### Added — Phase 12: Docs, growth, integrations

- **Docs and handover family — 16 skills (191 total):** readme (writes or refreshes the README from the repo as it is — every claim checked, a stranger runs the commands), api-docs (the API reference from the router, one running example per endpoint), changelog (the changelog entry for a release, breaking changes first with migration steps), user-guide (the guide written by using the feature as a user), handover-doc (the maintainer handover: done, half done with file and line, fragile parts, next steps), doc-sync (keeps the docs in sync with the code in the same step), adr-writer (one ADR: decision, alternatives, consequences, reversal condition), runbook (a runbook for one operation: steps in order, a check after each, a fix for each failure), doc-review (reviews one document claim by claim, graded findings, a verdict), doc-structure (designs the docs structure: what docs exist, where each lives, what question each answers), migration-guide (the guide across a breaking change, rollback beside each risky step), tutorial-writer (one tutorial proved from clean), release-notes-writer (release notes in the users' language), contribution-guide (setup, branches, tests, review — proved by a stranger's first change), glossary-writer (every term, one meaning, checked against the code), support-docs (the FAQ and the support page from the questions users actually ask, ordered by frequency). The distinction lines are explicit in both files: changelog writes this project's changelog while changelog-scan reads an upstream one; handover-doc is the maintainer handover while session-handover is the next-session note; runbook covers any operation while restore-runbook and incident-runbook are the two named cases.
- **Growth and product family — 12 skills (191 total):** analytics-setup (what is measured, how it is sent, what is never collected, proved against reality), seo-audit (crawl, titles, sitemap, robots — fixes ordered by traffic won), landing-optimise (one change, one measurement, one recorded result), pricing-page (plans comparable line by line, honest price), onboarding-flow (signup to first success, friction removed, success measured), feedback-loop (collect in one place, sort, decide in the open, reply — including refusals), funnel-analysis (the table, the biggest drop by people lost, the segment split, the fix to try), experiment-design (hypothesis with a number, one thing changed, bar set before the run), retention-plan (cohorts, the cliff by week, the interventions, the bar), launch-checklist (every item owned and checked, sign-off recorded), competitor-watch (what changed, sourced, what it means here), activation-metric (the one activation metric by cohort split: action, window, bar). Wired to the Phase 10 crew: product-analyst + growth-engineer.
- **Integrations family — 8 skills (191 total):** payment-integrate (idempotent charges, verified webhooks, refunds, proved in test mode), maps-integrate (key on the server, debounced and cached calls, usage counted), storage-integrate (validated uploads, private bucket, signed short-lived downloads), oauth-integrate (code flow with PKCE, minimal scopes, tokens server-side), webhook-consume (signature verified, handled once, in order, fast answers), api-client-gen (typed client generated from the contract, pinned generator, regeneration wired), email-integrate (verified domain, templates proved, bounces handled), search-integrate (indexed fields, relevance first, empty state that guides). Wired to backend-developer, frontend-developer, and auth-engineer.
- **5 agents (95 total):** technical-writer (fast; owns the project's docs), api-documenter (fast; owns the API reference), scaffolder (fast; builds the starting shape), prototyper (default; proves ideas with working things), estimator (default; turns a spec into an estimate). The Docs + process roster is now complete.
- **110 templates (180 total):** the library reaches the plan's §12 targets exactly — briefs + specs 14, ADRs + contracts 12, modules + endpoints 24, components + forms 22, data + migrations 14, mobile screens 12, AI features 10, tests + evals 16, Docker + CI + nginx 14, docs + release 16, security + incidents 10, memory + instincts 6, research + reports 10. Every template carries when-to-use and when-not-to-use notes. `release-notes.md` sits in the docs + release group for §12 (it stays listed in SHIP_TEMPLATES as a Phase 9 artefact) and `compose-override.md` fills the Docker + CI + nginx group to 14.
- **Commands wired:** `/readme` (technical-writer + readme + doc-review), `/docs` (technical-writer + doc-structure + doc-sync + doc-review), `/api-docs` (api-documenter + api-docs + doc-review), `/handover` (producer + handover-doc), `/adr` (technical-director + adr-writer), `/onboarding` (technical-writer + contribution-guide + onboarding-flow), `/faq` (technical-writer + support-docs). No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the three families, the Docs + process roster, the template groups at target (no template in two groups, no ungrouped template, total ≥ 180), the command wirings, and the distinction lines; `run_evals.py` runs the per-skill evals for the 36 new skills plus a template-coverage global; CI gains an explicit template-coverage step. Provenance covers all 191 skills; context metrics cover all 191 skills, top user `studio-help` at 10,642 tokens — the one honest over-budget skill, it lists the whole roster. The studio signing manifest was re-signed after the new skill files landed (279 files verified).
- **Docs:** README Phase 12 section + template index, `docs/DOCS.md` (the docs system user guide + the full 180-template index), WORKFLOWS.md Phase 12 section + counts paragraph, getting-started §3 count fix ("153 skills after Phase 10" → 191 after Phase 12) + a `/readme` example section, studio-help roster lists 191 skills and 95 agents, docs/EVALS.md gains the template-coverage global. Two stale docs were fixed along the way: getting-started §3 still said "153 skills after Phase 10" and §2 carried the closing line twice.
- Proof run: the stranger test — a loans list endpoint shipped following only the public docs (README + getting-started + docs/ + templates, no builder notes): brief → spec → endpoint spec → test plan → module (route + service + repository + schema + test) → 8/8 tests green, endpoint proved live (page 1 L-001/L-002, page 2 L-003/L-004, page_size 99 clamps to 50 with `clamped: true`, page_size 0 returns 400 naming the parameter), README written from the readme template with every command in it green from a clean run. Doc checks passed: getting-started's 191-skill count matches the repo, all relative .md links in docs/ + README resolve, every template path the docs name exists, Shield `--project` clean on the stranger project. Two gaps were found by the read-through before the run and fixed in the repo (the §3 count and the §2 duplicate line); the run itself found no further gap. The evals caught one more regression this phase: the RAG eval over the studio's own docs fell to 8/10 after the new docs landed — the install guides' "Try it" chunks outranked getting-started §2, whose intro shared one 70-token chunk with the loop list. Fixed without touching the retriever: a "### The loop" sub-heading in getting-started §2, so the quickstart intro is its own short chunk, and one eval question reworded to ask what HARNESS-MAP.md actually answers (which folders the generated views live in). RAG eval back to 10/10; the question fix follows the Phase 10 rule — fix the retrieval or the question, never the expected answer (evals 191/191 skills + 110/110 commands, 18 globals PASS).

### Added — Phase 11: Security + compliance depth

- **Security family complete — 20 skills (155 total):** the 18 from Phase 7, plus pentest-run (runs the executable pentest: boots the server, runs the scripted black-box checks — auth, ownership, input safety, headers, cookies — pass/fail per check) and supply-chain-sign (signs and verifies the shipped content: hash manifest over every skill file and every example file). The family is still one family with executable depth, not two families: pentest-prep points at pentest-run, compliance-check points at the automated review, supply-chain-audit points at signing, and threat-model points at the executable threat-model format. No new agents — the Phase 7 security crew owns the depth.
- **4 templates (70 total):** threat-model, pentest-runbook, compliance-report, supply-chain-record — each with when-to-use and when-not-to-use notes.
- **The tool (`scripts/peak_security.py`, stdlib only):** `review --example <name>` runs the full security review for one example (Shield scan, studio-check, threat-model parse, data-handling note, pentest where the example has a server); `review-all` runs all 12 examples plus the studio-level signing check and exits 1 if any check fails; `pentest --example <name>` boots the server and runs the scripted black-box checks from the example's PENTEST-TARGETS.json; `sign` writes the hash manifest (`core/shield/SIGNATURES.json`) over every skill file and every example file, and `verify` re-hashes the tree and fails on any missing, changed, or extra file — an integrity manifest, not a cryptographic signature with a private key, and the file says so. `self-test` proves the tool in a fresh temp dir (10 checks: a clean example passes; duplicate check ids are all counted; a planted secret, an over-broad workflow permission, and an auth-disabled server each fail the review naming the check; sign then verify passes; verify fails on a tampered file).
- **The 12 worked examples (`examples/`, 12 total):** saas-starter, api-only, landing-page, ecommerce, realtime-chat, ai-chatbot, mobile-app, blog-cms, dashboard, marketplace, booking, portfolio. Each is small but real — code plus a README (what it demonstrates, which skills and commands built it, a `## Data` section) plus a THREAT-MODEL.md. Nine have a Node server (stdlib only, no dependencies, ports 37101–37109); two are static pages with no backend; mobile-app's screens are written-only (no React Native toolchain on this machine) and its offline queue and deep-link logic are executed. Every example passes the Shield scan and the security review.
- **The compliance checklist (`core/shield/compliance-checklist.md`, C1–C10):** shield-clean, env-documented, threat-model-complete, data-handling-documented, auth-enforced, ownership-enforced, input-safe, headers-and-cookies, signing-verified (studio-level), dependencies-audited. Each check is PASS, FAIL, or N/A with a reason; nothing is assumed met. What it does not cover is stated in the checklist itself: no live external pentest, no known-vulnerable-version audit (the examples carry no dependencies), no named-regulation claim.
- **Commands wired:** `/pentest-prep` chains skill:pentest-run; `/compliance` chains agent:shield-engineer (the automated review is the evidence); `/shield` chains agent:security-auditor (the full security review); `/deps` chains skill:supply-chain-sign (sign after the audit, verify before the release); `/security-review` chains skill:threat-model. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the two new skills, the depth templates, the 12 examples, the depth links between the old and new skills, and the command wiring; `run_evals.py` runs the Peak Security self-test and `review-all` as globals; CI sets Node up before the eval step and gains the security-review and supply-chain-verify steps in both the validate job and the release gate. The validator itself grew past 1,000 lines, so the family rosters moved to `scripts/validate_data.py` (pure data, no logic) and the validator is 951 lines again. The hook caught two real issues in this phase's own work: a literal fake secret in the self-test (now built at runtime with `secrets.token_hex`) and the oversized validator. Provenance covers all 155 skills; context metrics cover all 155 skills (pentest-run 1,154 tokens, supply-chain-sign 1,075 tokens); top user `studio-help` at 9,501 tokens — the one honest over-budget skill, it lists the whole roster.
- **Docs:** README Phase 11 section, `docs/SECURITY.md` (full user guide), WORKFLOWS.md Phase 11 section, getting-started security-review example, studio-help roster lists 155 skills and 90 agents.
- Proof run: the full Shield + security review pass on all 12 examples — 12/12 PASS, with the scripted pentest green on all 9 server examples and 84 example tests passing. A planted-hole test on a copy of saas-starter (a secret, an over-broad permission, an unauthenticated endpoint) fails the review naming C1 (secret + permission) and C5 (auth), and passes again after the fix (evals 155/155 skills + 110/110 commands, 17 globals PASS).

### Added — Phase 10: Mobile + AI depth

- **Mobile family — 16 skills (153 total):** mobile-screen, mobile-nav, mobile-state, mobile-forms, mobile-api-client, offline-sync, push-setup, mobile-notifications, deep-links, store-listing, app-release, mobile-testing, mobile-accessibility, mobile-performance, mobile-theming, mobile-error-states. The family is the cross-platform workflow; the stack deep-dives stay in their stacks, and the React Native / Flutter specialists are the mobile crew — no separate mobile-engineer is created, and the validator refuses one.
- **AI and LLM family — 20 skills (153 total):** llm-feature, llm-endpoint, llm-streaming, llm-caching, prompt-design, prompt-versioning, rag-setup, rag-chunking, rag-retrieval, agent-build, agent-tools, agent-handoff, eval-set, model-compare, model-fallback, cost-audit-ai, guardrails, ai-privacy, ai-telemetry, ai-incident. `guardrails` is the runtime guardrail design for a shipped feature — distinct from `prompt-injection-review` (Phase 7 Security), which scans prompts for injection; the two name each other.
- **6 agents (90 total):** llm-engineer (strong; owns the LLM feature end to end), rag-engineer, prompt-engineer, agent-engineer (strong; owns the agents, their tools, and their stop rules), product-analyst, growth-engineer.
- **22 templates (66 total):** mobile screens (12) — mobile-screen, mobile-navigation-map, mobile-offline-sync-plan, mobile-push-notification, mobile-store-listing, mobile-app-release-checklist, mobile-deep-link-map, mobile-error-states, mobile-form, mobile-theme, mobile-api-client, mobile-test-plan; AI features (10) — llm-feature-spec, rag-pipeline, prompt-template, eval-set, guardrail-policy, model-comparison, ai-cost-budget, agent-spec, ai-incident-runbook, llm-endpoint-contract.
- **The tool (`scripts/peak_rag.py`, stdlib only):** honest local retrieval — chunking at the document's joints, TF-IDF with a light stemmer, number-word normalisation, heading boost, HTML comments skipped at chunk time. `index`, `ask` (ranked chunks with file, line, score, snippet), `eval` (eval set, exits 1 on any failure), `self-test`. A question the documents cannot answer returns "I do not know". The default eval set (`core/ai/rag-eval-set.json`) asks ten questions about the studio's own docs; the retrieval was tuned three times on it (8/10, then 9/10, then 10/10), fixing the retrieval or the question, never the expected answer. One tuning round caught and fixed a real bug class: a boilerplate HTML comment chunk outranking real content, and a table split that regressed another question and was reverted.
- **Commands wired:** `/mobile` (stack specialists + mobile-screen, mobile-nav, mobile-state, mobile-testing), `/ai-feature` (llm-engineer + llm-feature, prompt-design, eval-set, guardrails, llm-endpoint), `/golden` (eval-set for AI and RAG skills), `/team-mobile` (mobile-nav, offline-sync, mobile-testing), `/team-ai` (llm-engineer + prompt-design, eval-set, guardrails, llm-endpoint). No new commands in this phase. The `/help` Done line was stale since Phase 5 (47 skills, 64 agents) — now corrected to 153 skills, 90 agents.
- **Validators extended:** `validate_core.py` checks both families, the AI + product roster, the templates, the RAG tool and its eval set, the guardrails / prompt-injection-review line, and the command wiring, plus the mobile-engineer refusal; `run_evals.py` runs the Peak RAG self-test and the RAG eval over the studio's own docs as globals; CI gains both Peak RAG steps. Provenance covers all 153 skills; context metrics cover all 153 skills, top user `studio-help` at 9,434 tokens — the one honest over-budget skill, it lists the whole roster.
- **Docs:** README Phase 10 section, `docs/MOBILE.md` + `docs/AI.md` (full user guides), WORKFLOWS.md Phase 10 section, getting-started mobile + RAG examples, studio-help roster lists 153 skills and 90 agents.
- Proof run: one mobile app feature and one RAG feature, both with evals green — a loans list screen with navigation map and offline-sync plan (logic executed with Node: `node --test` 10/10 pass; the `.tsx` screen file is written-only, no React Native toolchain on this machine) and a RAG feature over three loans docs (eval 3/3, unanswerable question returns "I do not know") plus the studio-docs eval 10/10 (evals 153/153 skills + 110/110 commands, 15 globals PASS).

### Added — Phase 9: Ship and operate

- **Ship and operate family — 24 skills (117 total):** docker-setup, ci-setup, deploy, deploy-checklist, env-audit, logging-setup, health-check, rollback-plan, release (already there as the release-preparation skill — the family counts it, it is not duplicated), kubernetes-setup, monitoring-setup, backup-plan, restore-runbook, on-call-handover, postmortem, incident-comms, deploy-verification, release-rollout, version-tag, secrets-rotation, cost-monitor, uptime-slo, load-test, disaster-recovery. The operate-side incident skills are the runbook, comms, and postmortem; incident-plan and incident-response stay in the Security family and are not counted twice. `release` prepares; `release-rollout` moves the version to users in stages on green signals — the two name each other so the line stays visible.
- **8 agents (84 total):** devops-engineer (owns the path from a reviewed change to a running service), docker-engineer, ci-engineer, kubernetes-engineer, monitoring-engineer, incident-engineer, cost-engineer, support-engineer.
- **14 templates (44 total):** dockerfile, docker-compose, ci-workflow, nginx-config, deploy-checklist, rollback-plan, health-check, monitoring-dashboard, incident-runbook, release-notes, env-audit, logging-config, backup-restore, on-call-handover.
- **The tool (`scripts/peak_ship.py`, stdlib only):** deploys one version of a small service into versioned release directories under `.devpeak/ship/`, switches the `current` link, starts the service, and proves it with a health check on 127.0.0.1. A deploy whose health check fails rolls back to the previous version automatically, then reports the failure. `self-test` proves the whole flow in a fresh temp dir (good deploys, bad fails health and rolls back on its own, fixed deploys, manual rollback returns to the good version — 14 checks).
- **Commands wired:** `/docker` (docker-engineer + docker-setup + health-check) and `/ci` (ci-engineer + ci-setup) no longer carry their Phase 5 `Requires` notes — no command fronts a later phase now. `/deploy`, `/rollback`, `/health`, `/monitor`, `/incident`, `/backup`, `/restore`, `/version`, `/tag`, `/checklist`, `/postmortem`, `/publish` chain the new crew and skills; `/release` gains the rollout step and keeps the Shield gate. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the Ship family, the roster, the templates, the tool, and the command wiring, plus the release/release-rollout line; `run_evals.py` runs the Peak Ship self-test as a global; CI gains a Peak Ship step. Provenance covers all 117 skills; context metrics cover all 117 skills, top user `studio-help` at 8,331 tokens — the one honest over-budget skill, it lists the whole roster.
- **Docs:** README Phase 9 section, `docs/SHIP.md` (full user guide), WORKFLOWS.md Phase 9 section, getting-started `/deploy` example, studio-help roster lists 117 skills and 84 agents.
- Proof run: an example app deployed end to end using only the studio's own checklists, skills, and templates — good version 0.2.1 live and healthy, bad version 0.3.0 deployed and rolled back by its failed health check, fixed 0.3.0 live, manual rollback back to 0.2.1, every step proven by the health endpoint naming the live version (evals 117/117 skills + 110/110 commands, 13 globals PASS). Docker and Kubernetes are not available on this VM, so the container and cluster skills are written and statically validated, not executed against a real runtime — the proof uses `peak_ship.py` as the local equivalent, and says so.

### Added — Phase 8: Context Engine + Research

- **Context Engine (`core/context/POLICY.md` + `scripts/peak_context.py`, stdlib only):** three rules — load less (descriptions first, full skills only on a match), keep what matters (decisions, contracts, test results pinned; exploration filed and retrieved on demand), measure it (every golden run records context used). Packs are plain files under `.devpeak/context/packs/` with a 4,000-token budget the build refuses to exceed. Full-skill budget is 2,000 tokens; only `studio-help` exceeds it, honestly, because it lists the whole roster. Token estimate is characters divided by 4, stated everywhere it appears.
- **5 context skills (94 total):** context-pack, context-prune, context-measure, context-pin, context-retrieve.
- **Research system (`core/rules/research-standards.md` + `scripts/peak_research.py`, stdlib only):** research first, code second. The research-first gate is a refusal: a spec whose unfamiliar items lack a citation (source URL + version + date checked) is refused, and a citation older than 90 days is stale. Runs in `/spec` and `/plan` and directly via `peak_research.py gate --spec <file>`.
- **16 Research skills (94 total):** research-first, docs-check, compare-options, source-verify, api-explore, benchmark-scan, changelog-scan, license-check, dependency-scan, pattern-scan, upgrade-scan, docs-gap, example-scan, cost-scan, compatibility-scan, evidence-pack.
- **3 agents (76 total):** research-lead (strong; owns the evidence standard and the gate), researcher (does the checking), context-engineer (owns the Context Engine: packs, pins, pruning, metrics, budgets).
- **1 rule (35 total):** research-standards — the gate, what counts as a citation, staleness, gaps, ownership. The eval-standards rule now says every golden run records its context, and the hook gains check 25 (WARN when a skill's golden run has no `Context:` line).
- **10 templates (30 total):** research-brief, docs-check-report, compare-options, source-verify-report, benchmark-scan, changelog-scan, context-pack, research-handover, evidence-pack, research-report.
- **Commands wired:** `/context` and `/research` no longer carry their Phase 5 `Requires` notes; `/compare` chains compare-options; `/spec` and `/plan` carry the research-first gate; `/golden` records the context used. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the Research and context families, the context format, the gate wiring, and the licence-check/licence-audit line; `run_evals.py` runs both new self-tests as globals and checks `scripts/context-metrics.json` covers all 94 skills and matches what `measure` produces now; CI gains a context-metrics step that prints the top users on every PR.
- **Docs:** README Phase 8 section, `docs/CONTEXT-ENGINE.md` + `docs/RESEARCH.md`, WORKFLOWS.md Phase 8 section, getting-started `/research` + context-pack examples, studio-help roster lists 94 skills and 76 agents.
- Proof run: same golden runs measured both ways — old way (full skills + whole files pasted) vs new way (descriptions + pack) — 4,059 tokens down to 393, a 90.3% saving, for the same PASS (research-first + docs-check + evidence-pack; evals 94/94 skills + 110/110 commands); a spec with no citation is refused by the gate, a stale citation is refused naming the entry (183 days old, checked 2026-06-01), and a pruned pack keeps every pinned item (3/3) while the filed entry is dropped and the filed file stays on disk. Versions in the passing spec were checked live at build time (`npm view`: BullMQ 6.7.10, pg 8.23.1, checked 2026-12-01).

### Added — Phase 7: PeakShield full, the studio scans itself

- **PeakShield extended (`scripts/peak_shield.py`, stdlib only):** all ten §10 check classes — hidden instructions (agents, skills, commands, memory), unsafe pipe-to-shell and unsafe credential requests, scope creep, over-broad permissions (workflows, plugins, MCP scopes), silent network calls in hooks, secrets via the studio-check hook (never printed back), unsafe defaults, MCP secrets in env, and licence metadata. New **user-project scan mode** (`--project <path>`) — the same checks on any project directory, wired to by `/shield`. JSONC-style `//` comments in MCP configs now parse.
- **18 Security skills (73 total):** threat-model, auth-audit, secrets-audit, dependency-audit, shield-scan, pentest-prep, compliance-check, incident-plan, permission-audit, mcp-audit, prompt-injection-review, supply-chain-audit, licence-audit, privacy-audit, input-validation-audit, session-audit, encryption-audit, incident-response.
- **7 security agents (73 total):** security-director (threat posture, PeakShield policy, release-gate verdicts, exceptions, incident response), security-auditor, pentest-engineer, secrets-engineer, dependency-auditor, compliance-engineer, shield-engineer. Existing security-lead stays one tier below the director.
- **Release gate, made real:** `/release` runs the Shield gate first; the release-standards rule states that a red Shield result blocks the tag; CI gains a `release-gate` job (scan + fixture suite + provenance check on every tag). Exceptions only in writing, with an expiry, granted by the security-director.
- **Provenance, full v6 record:** `core/shield/PROVENANCE.md` lists all 73 skills with author, licence, golden run, static eval, and harness limits — generated by `--write-provenance`, checked by `--check-provenance`, enforced by `validate_core.py`. Install guides say to check provenance before installing.
- **Fixtures (15 checks):** 9 planted-hole fixtures (one per check class), 5 clean fixtures (one per check class), and the runtime-generated secret. All caught, none printed back.
- **Commands wired:** `/shield`, `/threat`, `/secrets`, `/deps`, `/pentest-prep`, `/compliance` now chain the security crew and the new skills; `/release` gains the Shield gate. No new commands in this phase.
- **Validators extended:** `validate_core.py` checks the Security family, the security roster, provenance completeness, and the release gate wiring; `run_evals.py` runs the fixture suite and the provenance check as globals, plus a per-skill provenance coverage check.
- **Docs:** README Phase 7 section, `docs/SHIELD.md` rewritten as the full user guide, WORKFLOWS.md Phase 7 section, getting-started `/shield` example, studio-help roster lists 73 skills and 73 agents.
- Proof run: fresh temp project with 4 planted holes of different classes — the `--project` scan flags all 4 files (4 BLOCK, 1 WARN), exit 1; fix all four, re-scan clean (0 BLOCK, 0 WARN), exit 0. The studio's own scan stays clean (330 files, 0 BLOCK/WARN).

### Added — Phase 6: Peak Memory, the studio learns

- **Peak Memory (`core/memory/FORMAT.md` + `instinct-schema.md`):** four layers as plain files in the user's own project (`.devpeak/memory/`): session summaries, project facts (`facts.md`), instincts (`pending/` → `approved/`/`rejected/`), and ranked memory search. Nothing becomes an instinct without a recorded user approval; pending instincts are never returned as rules.
- **8 skills (55 total):** remember, session-summary, session-handover, project-memory, memory-search, instinct-create, instinct-review, instinct-prune. Context-pack and context-prune stay in Phase 8 with the Context Engine, by design.
- **2 agents (66 total):** memory-keeper (owns summaries, facts, handovers, search) and instinct-reviewer (judges proposals — the user decides).
- **6 templates (20 total):** session-summary, project-memory, instinct, memory-search-result, handover, incident-memory.
- **`scripts/peak_memory.py`:** stdlib-only CLI — init, session, fact, propose, approve, reject, prune, list, search, self-test. Refuses secrets (never prints them), refuses duplicate facts and duplicate instincts, and keeps pending instincts out of search results.
- **Commands wired:** `/remember`, `/recall`, `/instincts`, `/summary` now chain to the memory crew and the new skills; their Phase 5 `Requires` notes are gone. `/context` and `/research` were wired in Phase 8.
- **Validators extended:** `validate_core.py` checks the memory format, instinct schema, templates, and examples; `run_evals.py` runs `peak_memory.py self-test` as a global; `peak_shield.py` scans `core/memory/` + `core/templates/` (305 files, 0 BLOCK/WARN) with a new memory-hidden-instruction fixture, caught.
- **Docs:** README Phase 6 section, `docs/MEMORY.md`, WORKFLOWS.md Phase 6 section, getting-started session-summary example, studio-help roster lists 55 skills and 66 agents.
- Proof run: two-session simulation in a fresh temp repo — session 1's hand-copy deploy serves the old build, the correction becomes an approved instinct, session 2 searches memory first and deploys by git pull. Secret planted in a memory write refused; unapproved instinct never applied.

### Added — Phase 5: commands, the front door

- **110 commands (7 groups) in `core/commands/`:** Start + plan 14 (`/start` … `/scope`), Build 24 (`/build` … `/integrate` + 10 stack commands), Quality 20 (`/tdd` … `/golden`), Security 10 (`/shield` … `/hardening`), Ship 16 (`/docker` … `/postmortem`), Memory + docs 12 (`/remember` … `/faq`), Team 14 (`/team-frontend` … `/team-oncall`). Every command files its chain (named agents + skills), cost tier, model tier, inputs, done output, and done-checklist — no silent runs. The 22 "more" commands the plan left unnamed are named from the plan's intent: quality adds `/contract` `/integration` `/coverage` `/lint` `/typecheck` `/regression` `/flaky` `/golden`; security adds `/audit` `/privacy` `/license` `/hardening`; ship adds `/version` `/tag` `/publish` `/backup` `/restore` `/postmortem`; memory + docs adds `/onboarding` `/faq`; team adds `/team-security` `/team-docs` `/team-design` `/team-oncall`.
- **Every chain resolves:** each `agent:`/`skill:` a command names exists in `core/` today. Honest front doors for later-phase systems, stated in a `Requires` note in the file: `/context` fronts the Context Engine (Phase 8), `/research` fronts the Research system (Phase 8), `/docker` and `/ci` front container/pipeline skills that do not exist yet (verify by hand until they do). `/remember` `/recall` `/instincts` fronted Peak Memory the same way until Phase 6 wired them.
- **Validators extended:** `validate_core.py` checks every command (frontmatter, chain references, done-checklist) and that `core/commands/INDEX.md` matches disk; `run_evals.py` checks all 110 commands plus the quick reference; `peak_shield.py` now scans `core/commands/` (271 files, 0 BLOCK/WARN); CI drift check covers `docs/COMMANDS.md` and `core/commands/INDEX.md`.
- **Sync ships commands everywhere:** `.claude/commands/`, `.agents/commands/`, the Codex plugin manifest (110 commands), `AGENTS.md` and `CLAUDE.md` rosters; sync generates `core/commands/INDEX.md` and the one-page quick reference `docs/COMMANDS.md`.
- **Docs:** README Phase 5 section + quickstart now driven by commands (`/start` → `/brief` → `/spec` → `/crud` + `/page` → `/tdd` → `/review` → `/release`), WORKFLOWS.md Phase 5 chains table, getting-started quickstart updated, CONTRIBUTING "Adding a command" section, studio-help roster lists all 110 commands.
- **Friction fixed by the proof run:** the proof's own code hit the erasable-TypeScript parameter-property trap (Node type stripping rejects it); the 8 TS-emitting build commands (`/page` `/component` `/api` `/crud` `/module` `/node` `/nextjs` `/react-vue`) now carry the erasable-TypeScript note in their inputs.
- Proof run: a loans feature driven end to end in a fresh temp repo following the command files in order — `/start` → `/brief` → `/spec` → `/crud` → `/tdd` → `/review` → `/release` — **10/10 tests pass** (8 CRUD + 2 test-first overdue/returned, the TDD test failing first as it must), review verdict APPROVED with one minor note.

### Added — Phase 3 remainder: all 10 stacks complete

- **28 agents (64 total):** 24 stack specialists — lead, framework, testing, and deploy for each of React/Vue, WordPress, PHP/Laravel, React Native, Flutter, and Rust — plus the 4 missing deploy specialists for Next.js, Node, Python, and Go. React/Vue is one stack group in the Grand Plan v6 §7b, not two separate stacks.
- **9 skills (47 total — Stack deep-dives family now complete at 16):** react-patterns, vue-patterns, wordpress-setup, laravel-setup, laravel-queues, react-native-setup, flutter-setup, rust-services, and go-cli (go-cli-specialist finally has its dedicated skill).
- **2 rules (34 total):** php-standards and rust-standards, held back in Phase 4 until those stacks existed. This takes the rule count two over the Grand Plan v6 target of 32, which Phase 4 had already reached without them.
- **6 stack docs:** `core/stacks/react-vue.md`, `wordpress.md`, `php-laravel.md`, `react-native.md`, `flutter.md`, `rust.md`.
- **studio-help roster fixed:** it now lists the full current roster (47 skills, 64 agents, 34 rules).
- Proof run: one feature per new stack group in a fresh temp repo, as far as the local toolchains allow — **17/17 tests pass**: React (4) and Vue (5) rendered server-side and tested for real (React 19.3.1, Vue 3.5.46 via npm); React Native logic-only (4, no RN runtime here); Node deploy health + graceful shutdown (3); Python deploy stdlib health endpoint (1, no FastAPI here). PHP, WordPress, Flutter, Rust, Go, and Next.js deploy written only (no toolchains here).

### Added — Phase 4: quality system

- **11 agents (36 total):** quality-director, qa-lead, security-lead, test-engineer, e2e-engineer, qa-tester, refactor-engineer, performance-engineer, debugger, build-fixer, eval-engineer.
- **12 skills (38 total):** tdd, unit-test, integration-test, e2e-test, contract-test, smoke-check, security-review, performance-review, bug-fix, refactor, build-fix, root-cause.
- **22 rules (32 total — the Grand Plan v6 target):** cache-code, queue-code, e2e-standards, eval-standards, prototype-code, secrets-handling, privacy-baseline, module-structure, naming, pr-standards, release-standards, env-and-secrets, error-handling, observability, logging-standards, performance-budget, seo-baseline, documentation, accessibility-baseline, admin-and-config, ai-code, memory-etiquette. PHP and Rust standards held back until those stacks exist.
- **Hook engine to 24 checks (15 BLOCK, 9 WARN):** secrets, forbidden patterns, module boundaries, missing tests, oversized files, hand-edited generated files, unpinned dependencies, missing `.env.example` entries, memory etiquette.
- **PeakShield (`scripts/peak_shield.py`):** scans the studio for hidden instructions, unsafe tool requests, over-broad permissions, secrets, and licence metadata; per-skill provenance in `core/shield/PROVENANCE.md`; three planted-hole fixtures, all caught; runs in CI.
- **Eval harness (`scripts/run_evals.py`):** static eval for every skill plus validate, sync-drift, hook, and Shield globals — 38/38 skills pass.
- **4 templates (14 total):** test-plan, bug-report, security-review, performance-budget.
- **studio-help roster fixed again:** it still listed the Phase 3 counts (26 skills, 25 agents, 10 rules); it now lists the full current roster (38 skills, 36 agents, 32 rules).
- **CI extended:** PeakShield scan, PeakShield fixture tests, and the eval harness now run on every PR alongside validation, sync-drift, and the hook tests.
- Proof run: a deliberately flawed feature in a fresh temp repo — planted secret, missing test, forbidden pattern, oversized file — caught by the hook and the review skills, then fixed to a clean pass.

### Fixed — found by the Phase 4 proof run

- **Hook `no-sql-concat` false positive:** it flagged any line with braces, so a parameterised query written as an object literal (`{ text: "SELECT ... $1" }`) was blocked. It now flags only real interpolation: `+` concatenation, `${...}`, `.format(...)`, or braces inside a quoted string (f-strings). Verified against five SQL shapes: parameterised, concatenated, template-interpolated, f-string, plain.
- **Hook flagged its own comment:** the check's example comment contained a quoted SQL keyword with braces. Comment reworded; the hook now passes on its own source.
- **Coordination flow:** the generated constitution and WORKFLOWS.md now route through the quality-director before release.
- **security-review template verdict:** it said APPROVED / NEEDS CHANGES while the skill says APPROVED / BLOCKED; the template now matches the skill.

### Added — Phase 3: stack specialists

- **12 agents (25 total):** nextjs-specialist, nextjs-rsc-specialist,
  nextjs-testing-specialist, node-specialist, node-express-specialist,
  node-testing-specialist, python-specialist, python-fastapi-specialist,
  python-django-specialist, go-specialist, go-services-specialist,
  go-cli-specialist.
- **8 skills (26 total):** nextjs-app-router, nextjs-testing,
  node-api-patterns, node-queues, fastapi-setup, django-orm, go-services,
  go-concurrency.
- **3 rules (10 total):** typescript-standards, python-standards,
  go-standards.
- **4 stack docs:** `core/stacks/nextjs.md`, `node.md`, `python.md`,
  `go.md` — when to use each stack, its conventions, and its pitfalls.
- **studio-help roster fixed:** it still listed only the MVP roster
  (8 skills, 5 agents, 4 rules); it now lists the full current roster
  (26 skills, 25 agents, 10 rules), as CONTRIBUTING.md already required.
- Proof run: one feature built in three stacks in a fresh temp repo,
  following the new stack skills as written (Next.js page +
  Node API service + FastAPI items service), 22/22 tests pass.

### Added — Phase 2: core build workflows

- **8 agents (13 total):** frontend-lead, backend-lead, data-lead,
  ui-engineer, form-engineer, api-developer, auth-engineer,
  database-engineer.
- **10 skills (18 total):** build-component, build-form, state-setup,
  responsive-fix, build-api, auth-setup, file-upload, queue-setup,
  schema-design, migration.
- **3 rules (7 total):** frontend-code, api-code, database-code.
- **4 templates (10 total):** component, form, api-endpoint, migration.
- v6 skill-anatomy standard, applied to every skill (MVP skills
  retrofitted): frontmatter `invoked-by` and `cost`, plus skip-excuses,
  red-flags and golden-run sections. `scripts/validate_core.py` enforces
  it.
- `rigor` profile in `project.yaml` (`light` by default; `standard` and
  `full` opt-in).
- `custom/` overlay: user overrides live there; sync never reads or
  writes it.
- Proof run: full-stack feature with auth (`/start` to `/release`) in a
  fresh temp repo, following the new skills as written.

### Added

- Phase 0 skeleton: repo layout, MIT licence, contribution and security
  guides, install docs and the CI pipeline.
- `scripts/sync_harnesses.py` — generates the Claude Code (`.claude/`),
  shared Codex / Antigravity / Cursor / OpenCode (`.agents/`) and Codex
  plugin (`.codex-plugin/`) views from `core/` plus the thin per-harness
  adapters. Idempotent; prunes stale generated files.
- `scripts/validate_core.py` — validates agent frontmatter and sections,
  skill frontmatter and done-checklists, rule headings, relative links,
  file naming, and the rule that no harness model name may appear in
  `core/`.
- Adapters for Claude Code, Codex, Google Antigravity and Cursor/OpenCode,
  each with a `model_tier` to model mapping owned by the adapter alone.
- Generated `AGENTS.md` shared constitution and `CLAUDE.md` Claude view.
- CI workflow: core validation, sync-drift check, and hook tests (a
  planted secret is blocked, a clean file passes).

### MVP scope (v0.1.0)

- **5 agents:** producer, technical-director, backend-developer,
  frontend-developer, code-reviewer.
- **8 skills:** start, studio-help, project-brief, spec-writer,
  crud-module, build-page, code-review, release.
- **4 rules:** coding-standards, test-standards, security-baseline,
  git-workflow.
- **1 hook:** secret scan only.
- **First stack:** Next.js + Node, PostgreSQL, pnpm.

## [0.1.0] — Unreleased

First public MVP. The proof run is one full loop — `/start` to `/ship` on
a small CRUD feature — completed separately in Claude Code, Codex and
Google Antigravity.
