#!/usr/bin/env python3
"""Family rosters for scripts/validate_core.py.

The validator grew past 1,000 lines, so the per-family skill, agent,
and template tuples live here — pure data, no logic. validate_core.py
imports them; nothing else does.
"""

SECURITY_SKILLS = (
    "threat-model", "auth-audit", "secrets-audit", "dependency-audit",
    "shield-scan", "pentest-prep", "compliance-check", "incident-plan",
    "permission-audit", "mcp-audit", "prompt-injection-review",
    "supply-chain-audit", "licence-audit", "privacy-audit",
    "input-validation-audit", "session-audit", "encryption-audit",
    "incident-response", "pentest-run", "supply-chain-sign")
SECURITY_AGENTS = (
    "security-director", "security-auditor", "pentest-engineer",
    "secrets-engineer", "dependency-auditor", "compliance-engineer",
    "shield-engineer")

# Security + compliance depth (Phase 11): the 12 worked examples and
# the four depth templates.
SECURITY_EXAMPLES = (
    "saas-starter", "api-only", "landing-page", "ecommerce",
    "realtime-chat", "ai-chatbot", "mobile-app", "blog-cms",
    "dashboard", "marketplace", "booking", "portfolio")
SECURITY_TEMPLATES = (
    "threat-model.md", "pentest-runbook.md", "compliance-report.md",
    "supply-chain-record.md")

RESEARCH_SKILLS = (
    "research-first", "docs-check", "compare-options", "source-verify",
    "api-explore", "benchmark-scan", "changelog-scan", "license-check",
    "dependency-scan", "pattern-scan", "upgrade-scan", "docs-gap",
    "example-scan", "cost-scan", "compatibility-scan", "evidence-pack")
CONTEXT_SKILLS = (
    "context-pack", "context-prune", "context-measure", "context-pin",
    "context-retrieve")
RESEARCH_AGENTS = (
    "research-lead", "researcher", "context-engineer")
RESEARCH_TEMPLATES = (
    "research-brief.md", "docs-check-report.md", "compare-options.md",
    "source-verify-report.md", "benchmark-scan.md", "changelog-scan.md",
    "context-pack.md", "research-handover.md", "evidence-pack.md",
    "research-report.md")

# Ship and operate (Phase 9): the 24-skill family counts the release
# skill, which already existed as the release-preparation skill — the
# family is complete with 23 new skills beside it. The operate-side
# incident skills are the runbook, comms, and postmortem; the
# incident-plan and incident-response skills belong to the Security
# family and are not counted twice.
SHIP_SKILLS = (
    "docker-setup", "ci-setup", "deploy", "deploy-checklist",
    "env-audit", "logging-setup", "health-check", "rollback-plan",
    "release", "kubernetes-setup", "monitoring-setup", "backup-plan",
    "restore-runbook", "on-call-handover", "postmortem",
    "incident-comms", "deploy-verification", "release-rollout",
    "version-tag", "secrets-rotation", "cost-monitor", "uptime-slo",
    "load-test", "disaster-recovery", "canary-deploy", "feature-flag")
SHIP_AGENTS = (
    "devops-engineer", "docker-engineer", "ci-engineer",
    "kubernetes-engineer", "monitoring-engineer", "incident-engineer",
    "cost-engineer", "support-engineer")
SHIP_TEMPLATES = (
    "dockerfile.md", "docker-compose.md", "ci-workflow.md",
    "nginx-config.md", "deploy-checklist.md", "rollback-plan.md",
    "health-check.md", "monitoring-dashboard.md", "incident-runbook.md",
    "release-notes.md", "env-audit.md", "logging-config.md",
    "backup-restore.md", "on-call-handover.md")

# Mobile + AI depth (Phase 10): the 16-skill Mobile family and the
# 20-skill AI and LLM family. The Mobile family is the cross-platform
# workflow (screens, nav, offline, push, store, release, deep links);
# the stack deep-dives stay in their stacks — react-native-setup and
# flutter-setup are the stack skills, and the React Native / Flutter
# specialist agents are the mobile crew, so no separate
# mobile-engineer is created. The AI family counts guardrails, which
# is the runtime guardrail design for a shipped feature — distinct
# from prompt-injection-review (Phase 7 Security), which scans
# prompts for injection.
MOBILE_SKILLS = (
    "mobile-screen", "mobile-nav", "mobile-state", "mobile-forms",
    "mobile-api-client", "offline-sync", "push-setup",
    "mobile-notifications", "deep-links", "store-listing",
    "app-release", "mobile-testing", "mobile-accessibility",
    "mobile-performance", "mobile-theming", "mobile-error-states")
AI_SKILLS = (
    "llm-feature", "llm-endpoint", "llm-streaming", "llm-caching",
    "prompt-design", "prompt-versioning", "rag-setup", "rag-chunking",
    "rag-retrieval", "agent-build", "agent-tools", "agent-handoff",
    "eval-set", "model-compare", "model-fallback", "cost-audit-ai",
    "guardrails", "ai-privacy", "ai-telemetry", "ai-incident")
AI_AGENTS = (
    "llm-engineer", "rag-engineer", "prompt-engineer",
    "agent-engineer", "product-analyst", "growth-engineer")
MOBILE_TEMPLATES = (
    "mobile-screen.md", "mobile-navigation-map.md",
    "mobile-offline-sync-plan.md", "mobile-push-notification.md",
    "mobile-store-listing.md", "mobile-app-release-checklist.md",
    "mobile-deep-link-map.md", "mobile-error-states.md",
    "mobile-form.md", "mobile-theme.md", "mobile-api-client.md",
    "mobile-test-plan.md")
AI_TEMPLATES = (
    "llm-feature-spec.md", "rag-pipeline.md", "prompt-template.md",
    "eval-set.md", "guardrail-policy.md", "model-comparison.md",
    "ai-cost-budget.md", "agent-spec.md", "ai-incident-runbook.md",
    "llm-endpoint-contract.md")

# Docs, growth, integrations (Phase 12). The Docs family counts the
# changelog skill, which writes this project's changelog — distinct
# from changelog-scan (Research), which reads an upstream project's
# changelog before an upgrade. handover-doc writes the maintainer
# handover document — distinct from session-handover (Memory), which
# writes the note for the next session. runbook writes the runbook
# for any operation — distinct from restore-runbook (Ship, restoring
# data) and incident-runbook (the incident template). The Docs +
# process roster (6) is now complete: technical-writer,
# api-documenter, scaffolder, prototyper, researcher (already
# existed), estimator.
DOCS_SKILLS = (
    "readme", "api-docs", "changelog", "user-guide", "handover-doc",
    "doc-sync", "adr-writer", "runbook", "doc-review", "doc-structure",
    "migration-guide", "tutorial-writer", "release-notes-writer",
    "contribution-guide", "glossary-writer", "support-docs")
GROWTH_SKILLS = (
    "analytics-setup", "seo-audit", "landing-optimise", "pricing-page",
    "onboarding-flow", "feedback-loop", "funnel-analysis",
    "experiment-design", "retention-plan", "launch-checklist",
    "competitor-watch", "activation-metric")
INTEGRATION_SKILLS = (
    "payment-integrate", "maps-integrate", "storage-integrate",
    "oauth-integrate", "webhook-consume", "api-client-gen",
    "email-integrate", "search-integrate")
DOCS_AGENTS = (
    "technical-writer", "api-documenter", "scaffolder", "prototyper",
    "estimator")

# Build backend (Phase 2 remainder, slice 2). The plan §8 names 12 skills
# (build-api, crud-module, auth-setup, rbac-setup, file-upload,
# email-setup, queue-setup, cache-setup, search-setup, realtime-setup,
# webhook-setup, billing-setup) and leaves 18 slots unnamed ("+ 18 more").
# One unnamed slot was already filled by node-queues (Phase 3 remainder);
# the other 17 were named in slice 2: api-versioning, rate-limit,
# pagination, error-handling, request-validation, service-layer,
# repository-pattern, middleware, background-worker, cron-job,
# event-handler, graphql-api, websocket-api, dto-design, cache-layer,
# connection-pool, api-gateway. The plan's 9 backend agents are
# backend-developer, api-developer, auth-engineer, payments-engineer,
# queue-engineer, realtime-engineer, search-engineer, email-engineer,
# file-engineer; the first three already exist.
BACKEND_SKILLS = (
    "build-api", "crud-module", "auth-setup", "rbac-setup",
    "file-upload", "email-setup", "queue-setup", "cache-setup",
    "search-setup", "realtime-setup", "webhook-setup", "billing-setup",
    "node-queues", "api-versioning", "rate-limit", "pagination",
    "error-handling", "request-validation", "service-layer",
    "repository-pattern", "middleware", "background-worker", "cron-job",
    "event-handler", "graphql-api", "websocket-api", "dto-design",
    "cache-layer", "connection-pool", "api-gateway")
BACKEND_AGENTS = (
    "backend-developer", "api-developer", "auth-engineer",
    "payments-engineer", "queue-engineer", "realtime-engineer",
    "search-engineer", "email-engineer", "file-engineer")

# Build frontend (Phase 2 remainder, slice 3). The plan §8 names 12 skills
# (build-page, build-component, build-form, state-setup, responsive-fix,
# a11y-check, design-to-code, theme-setup, animation-pass, design-system,
# seo-page, i18n-ready) and leaves 16 slots unnamed ("+ 16 more").
# Five of the named skills already exist (build-page, build-component,
# build-form, state-setup, responsive-fix); the other 7 were built in
# slice 3, along with the 16 unnamed slots, named in slice 3:
# component-library, form-validation, client-routing, data-fetching,
# loading-states, error-states, navigation, data-table, modal-dialog,
# dark-mode, image-optimise, font-setup, css-architecture,
# toast-notifications, charts-ui, keyboard-navigation. The plan's 7
# frontend agents are frontend-developer, ui-engineer, ux-engineer,
# design-system-engineer, animation-engineer, form-engineer,
# state-engineer; the first, second and sixth already exist.
FRONTEND_SKILLS = (
    "build-page", "build-component", "build-form", "state-setup",
    "responsive-fix", "a11y-check", "design-to-code", "theme-setup",
    "animation-pass", "design-system", "seo-page", "i18n-ready",
    "component-library", "form-validation", "client-routing",
    "data-fetching", "loading-states", "error-states", "navigation",
    "data-table", "modal-dialog", "dark-mode", "image-optimise",
    "font-setup", "css-architecture", "toast-notifications",
    "charts-ui", "keyboard-navigation")
FRONTEND_AGENTS = (
    "frontend-developer", "ui-engineer", "ux-engineer",
    "design-system-engineer", "animation-engineer", "form-engineer",
    "state-engineer")

# Start and plan (Phase 2 remainder, slice 4). The plan §8 names 14
# skills (start, studio-help, brainstorm, project-brief, spec-writer,
# estimate, task-breakdown, sprint-plan, sprint-status, roadmap,
# risk-register, stakeholder-map, discovery, feasibility) and leaves
# 8 slots unnamed ("+ 8 more"). Four of the named skills already
# exist (start, studio-help, project-brief, spec-writer); the other
# 10 were built in slice 4, along with the 8 unnamed slots, named in
# slice 4: milestone-plan, dependency-map, assumption-log,
# capacity-plan, backlog-groom, sprint-retro, success-criteria,
# kickoff. The plan names no agent group for this family — it is
# served by producer and technical-director (Tier 1, both exist)
# and the estimator (Docs + process, exists); those three are listed
# as the serving agents, not as new seats.
START_PLAN_SKILLS = (
    "start", "studio-help", "brainstorm", "project-brief",
    "spec-writer", "estimate", "task-breakdown", "sprint-plan",
    "sprint-status", "roadmap", "risk-register", "stakeholder-map",
    "discovery", "feasibility", "milestone-plan", "dependency-map",
    "assumption-log", "capacity-plan", "backlog-groom", "sprint-retro",
    "success-criteria", "kickoff")
START_PLAN_AGENTS = (
    "producer", "technical-director", "estimator")

# Data (Phase 2 remainder, slice 5). The plan §8 names 10 skills
# (schema-design, migration, seed-data, query-optimise, backup-plan,
# data-import, data-export, index-audit, etl-pipeline, data-quality)
# and leaves 10 slots unnamed ("+ 10 more"). Three of the named
# skills already exist (schema-design, migration, backup-plan); the
# other 7 were built in slice 5, along with the 10 unnamed slots,
# named in slice 5: schema-review, query-plan, data-dictionary,
# audit-log, soft-delete, multi-tenant-data, data-retention,
# replication-setup, data-partition, data-anonymise. The plan's 6
# Data agents are database-engineer, cache-engineer,
# migration-engineer, analytics-engineer, etl-engineer,
# backup-engineer; the first already exists, the other 5 were built
# in slice 5. The plan also names backup-plan under Data and
# load-test under Quality testing — both are counted in their plan
# family here, not in Ship (see the audit note below).
DATA_SKILLS = (
    "schema-design", "migration", "seed-data", "query-optimise",
    "backup-plan", "data-import", "data-export", "index-audit",
    "etl-pipeline", "data-quality", "schema-review", "query-plan",
    "data-dictionary", "audit-log", "soft-delete",
    "multi-tenant-data", "data-retention", "replication-setup",
    "data-partition", "data-anonymise")
DATA_AGENTS = (
    "database-engineer", "cache-engineer", "migration-engineer",
    "analytics-engineer", "etl-engineer", "backup-engineer")

# Quality testing (Phase 2 remainder, slice 6). The plan §8 names 10
# skills (tdd, unit-test, integration-test, e2e-test, contract-test,
# load-test, smoke-check, visual-regression, mutation-test,
# flaky-fix) and leaves 14 slots unnamed ("+ 14 more"). Seven of
# the named skills already exist; the other 3 were built in slice 6,
# along with the 14 unnamed slots, named in slice 6: coverage-gate,
# test-data, snapshot-test, property-test, api-test,
# performance-test, accessibility-test, regression-test,
# test-isolation, test-review, chaos-test, database-test,
# mock-strategy, acceptance-test. The plan names no new agents for
# this family — the Quality group (test-engineer, e2e-engineer,
# qa-tester, code-reviewer, refactor-engineer,
# performance-engineer, debugger, build-fixer, eval-engineer)
# already exists in full, and serves it. The plan's Quality
# commands (/tdd, /test, /e2e, /review, /security-review, /perf,
# /a11y, /smoke, /fix, /debug, /refactor, /verify, + 8 more) all
# exist; /flaky now chains flaky-fix and /regression now chains
# regression-test. load-test belongs to Quality testing (plan §8
# names it there), not Ship — see the audit note below.
QUALITY_TESTING_SKILLS = (
    "tdd", "unit-test", "integration-test", "e2e-test",
    "contract-test", "load-test", "smoke-check",
    "visual-regression", "mutation-test", "flaky-fix",
    "coverage-gate", "test-data", "snapshot-test",
    "property-test", "api-test", "performance-test",
    "accessibility-test", "regression-test", "test-isolation",
    "test-review", "chaos-test", "database-test",
    "mock-strategy", "acceptance-test")
QUALITY_TESTING_AGENTS = (
    "test-engineer", "e2e-engineer", "qa-tester", "code-reviewer",
    "refactor-engineer", "performance-engineer", "debugger",
    "build-fixer", "eval-engineer")

# Quality review (Phase 2 remainder, slice 7). The plan §8 names 8
# skills (code-review, security-review, performance-review, bug-fix,
# refactor, build-fix, root-cause, tech-debt) and leaves 10 slots
# unnamed ("+ 10 more"). Seven of the named skills already exist;
# tech-debt was built in slice 7, along with the 10 unnamed slots,
# named in slice 7: api-review, ui-review, dependency-review,
# migration-review, config-review, logging-review,
# error-handling-review, dead-code-review, design-review,
# review-response. The plan names no new agents for this family —
# the Quality group (test-engineer, e2e-engineer, qa-tester,
# code-reviewer, refactor-engineer, performance-engineer, debugger,
# build-fixer, eval-engineer) already exists in full, and serves it.
# The plan's Quality commands (/tdd, /test, /e2e, /review,
# /security-review, /perf, /a11y, /smoke, /fix, /debug, /refactor,
# /verify, + 8 more) all exist; none chains a slice-7 skill —
# /review stays per-change (code-review) and tech-debt is a register,
# not a per-change step. No new commands invented.
QUALITY_REVIEW_SKILLS = (
    "code-review", "security-review", "performance-review",
    "bug-fix", "refactor", "build-fix", "root-cause", "tech-debt",
    "api-review", "ui-review", "dependency-review",
    "migration-review", "config-review", "logging-review",
    "error-handling-review", "dead-code-review", "design-review",
    "review-response")
QUALITY_REVIEW_AGENTS = QUALITY_TESTING_AGENTS

# Prototype and explore (Phase 2 remainder, slice 1). The plan §8
# names 6 skills (prototype, spike, poc-to-production, cut-scope,
# mvp-scope, experiment) and leaves 6 slots unnamed ("+ 6 more").
# The 6 unnamed slots were named in slice 1: wireframe,
# clickable-prototype, stub-api, prototype-review, demo-prototype,
# prototype-measure. No new agents: the plan's prototyper agent
# already exists in the Docs + process roster. No new commands:
# the plan names none for this family.
PROTOTYPE_SKILLS = (
    "prototype", "spike", "poc-to-production", "cut-scope",
    "mvp-scope", "experiment", "wireframe", "clickable-prototype",
    "stub-api", "prototype-review", "demo-prototype",
    "prototype-measure")
PROTOTYPE_AGENTS = ("prototyper",)

# Evals at scale (Phase 13) — coverage audit data.
#
# The Grand Plan v6 §8 names 320 skills in 18 families, but only
# lists representatives per family ("+ N more" for the rest), so the
# full 320 roster was never enumerated. This table is the audit's
# assignment: every skill on disk belongs to exactly one family,
# decided by the plan's named lists first and by best fit second.
# Two honest findings live here:
#   * backup-plan belongs to Data (plan §8 names it there) and
#     load-test belongs to Quality testing (plan §8 names it there);
#     Phase 9 counted both inside Ship, so Ship is 22/24, not 24/24.
#   * context-measure, context-pin, context-retrieve (Phase 8) and
#     pentest-run, supply-chain-sign (Phase 11 depth) are extras
#     beyond the plan's families — 5 skills the plan never named.
# The Team views family (10) is commands, not skills: team-frontend,
# team-backend, team-fullstack, team-qa, team-devops, team-mobile,
# team-review, team-ai, team-data, team-release — all 10 exist as
# commands. Four more team commands exist beyond the plan's ten
# (team-design, team-docs, team-oncall, team-security).
FAMILY_TARGETS = {
    "Start and plan": 22,
    "Research": 16,
    "Build frontend": 28,
    "Build backend": 30,
    "Data": 20,
    "Mobile": 16,
    "AI and LLM": 20,
    "Quality testing": 24,
    "Quality review": 18,
    "Security": 18,
    "Ship and operate": 24,
    "Docs and handover": 16,
    "Prototype and explore": 12,
    "Memory and learning": 10,
    "Stack deep-dives": 16,
    "Integrations": 8,
    "Team views": 10,
    "Growth and product": 12,
}
# Skills the plan names per family (representatives only). Everything
# the plan names that is not on disk is a named missing skill; the
# rest of each family's gap is unnamed slots ("+ N more" in the plan).
FAMILY_PLAN_NAMED = {
    "Start and plan": (
        "start", "studio-help", "brainstorm", "project-brief",
        "spec-writer", "estimate", "task-breakdown", "sprint-plan",
        "sprint-status", "roadmap", "risk-register", "stakeholder-map",
        "discovery", "feasibility"),
    "Research": (
        "research-first", "docs-check", "compare-options",
        "source-verify", "api-explore", "benchmark-scan",
        "changelog-scan", "license-check"),
    "Build frontend": (
        "build-page", "build-component", "build-form", "state-setup",
        "responsive-fix", "a11y-check", "design-to-code", "theme-setup",
        "animation-pass", "design-system", "seo-page", "i18n-ready"),
    "Build backend": (
        "build-api", "crud-module", "auth-setup", "rbac-setup",
        "file-upload", "email-setup", "queue-setup", "cache-setup",
        "search-setup", "realtime-setup", "webhook-setup",
        "billing-setup"),
    "Data": (
        "schema-design", "migration", "seed-data", "query-optimise",
        "backup-plan", "data-import", "data-export", "index-audit",
        "etl-pipeline", "data-quality"),
    "Mobile": (
        "mobile-screen", "mobile-nav", "offline-sync", "push-setup",
        "store-listing", "app-release", "deep-links"),
    "AI and LLM": (
        "llm-feature", "rag-setup", "prompt-design", "agent-build",
        "eval-set", "model-compare", "cost-audit-ai", "guardrails"),
    "Quality testing": (
        "tdd", "unit-test", "integration-test", "e2e-test",
        "contract-test", "load-test", "smoke-check",
        "visual-regression", "mutation-test", "flaky-fix"),
    "Quality review": (
        "code-review", "security-review", "performance-review",
        "bug-fix", "refactor", "build-fix", "root-cause", "tech-debt"),
    "Security": (
        "threat-model", "auth-audit", "secrets-audit",
        "dependency-audit", "shield-scan", "pentest-prep",
        "compliance-check", "incident-plan"),
    "Ship and operate": (
        "docker-setup", "ci-setup", "deploy", "deploy-checklist",
        "env-audit", "logging-setup", "health-check", "rollback-plan",
        "release", "kubernetes-setup", "monitoring-setup"),
    "Docs and handover": (
        "readme", "api-docs", "changelog", "user-guide",
        "handover-doc", "doc-sync", "adr-writer", "runbook"),
    "Prototype and explore": (
        "prototype", "spike", "poc-to-production", "cut-scope",
        "mvp-scope", "experiment"),
    "Memory and learning": (
        "remember", "session-summary", "instinct-create",
        "instinct-review", "memory-search", "context-pack",
        "context-prune"),
    "Stack deep-dives": (
        "nextjs-upgrade", "django-orm", "go-concurrency",
        "laravel-queues"),
    "Integrations": (
        "payment-integrate", "maps-integrate", "storage-integrate",
        "oauth-integrate", "webhook-consume", "api-client-gen"),
    "Team views": (
        "team-frontend", "team-backend", "team-fullstack", "team-qa",
        "team-devops", "team-mobile", "team-review", "team-ai",
        "team-data", "team-release"),
    "Growth and product": (
        "analytics-setup", "seo-audit", "landing-optimise",
        "pricing-page", "onboarding-flow", "feedback-loop"),
}
# Audit assignment: every skill on disk, exactly one family. The
# "extra" families hold the 6 skills no plan family names.
FAMILY_MEMBERS = {
    "Start and plan": START_PLAN_SKILLS,
    "Research": RESEARCH_SKILLS,
    "Build frontend": FRONTEND_SKILLS,
    "Build backend": BACKEND_SKILLS,
    "Data": DATA_SKILLS,
    "Mobile": MOBILE_SKILLS,
    "AI and LLM": AI_SKILLS,
    "Quality testing": QUALITY_TESTING_SKILLS,
    "Quality review": QUALITY_REVIEW_SKILLS,
    "Security": (
        "threat-model", "auth-audit", "secrets-audit",
        "dependency-audit", "shield-scan", "pentest-prep",
        "compliance-check", "incident-plan", "permission-audit",
        "mcp-audit", "prompt-injection-review", "supply-chain-audit",
        "licence-audit", "privacy-audit", "input-validation-audit",
        "session-audit", "encryption-audit", "incident-response"),
    "Security depth (extra)": ("pentest-run", "supply-chain-sign"),
    "Ship and operate": tuple(
        s for s in SHIP_SKILLS if s not in ("backup-plan", "load-test")),
    "Docs and handover": DOCS_SKILLS,
    "Prototype and explore": PROTOTYPE_SKILLS,
    "Memory and learning": (
        "remember", "session-summary", "instinct-create",
        "instinct-review", "memory-search", "context-pack",
        "context-prune", "session-handover", "project-memory",
        "instinct-prune"),
    "Context Engine (extra)": CONTEXT_SKILLS[2:],
    "Stack deep-dives": (
        "nextjs-app-router", "nextjs-testing", "node-api-patterns",
        "react-patterns", "vue-patterns", "fastapi-setup",
        "django-orm", "go-concurrency", "go-services",
        "laravel-setup", "laravel-queues", "flutter-setup",
        "react-native-setup", "wordpress-setup", "rust-services",
        "nextjs-upgrade"),
    # Slice 8 (Phase 2 remainder): go-cli moves out of the plan
    # family. The plan names 4 Stack deep-dives + 12 unnamed slots
    # = 16; the family held 3 named + 13 unnamed fills = 16 while
    # nextjs-upgrade was still missing, so exactly one unnamed fill
    # was surplus and the plan gives no way to identify it by name.
    # The call, recorded here and in CHANGELOG: go-cli is the extra.
    # Go is the only stack holding three deep-dives (go-cli,
    # go-concurrency, go-services) while the other nine hold one or
    # two, go-cli was the third Go deep-dive added (Phase 3
    # remainder, after go-concurrency and go-services in Phase 3),
    # and building a CLI tool is a general build artefact rather
    # than a framework deep-dive in the plan's own terms (framework
    # patterns, testing, deployment, migration, upgrade). go-cli
    # stays on disk, evaluated, synced, and usable — it simply
    # stops counting toward the 320, exactly like pentest-run and
    # supply-chain-sign. One-line reversal if Sir disagrees.
    "Stack deep-dives (extra)": ("go-cli",),
    "Integrations": INTEGRATION_SKILLS,
    "Growth and product": GROWTH_SKILLS,
}
# Team views are commands. The plan's ten, all present on disk.
TEAM_VIEWS = (
    "team-frontend", "team-backend", "team-fullstack", "team-qa",
    "team-devops", "team-mobile", "team-review", "team-ai",
    "team-data", "team-release")
# Agent roster (plan §7, 120 seats). The 4 agents on disk outside
# this roster are context-engineer, instinct-reviewer,
# memory-keeper (Phase 6/8 additions) and laravel-framework-specialist
# (the PHP/Laravel framework seat, named differently on disk — the
# roster calls it php-laravel-framework-specialist).
AGENT_ROSTER = {
    "Tier 1 directors (5)": (
        "studio-director", "technical-director", "producer",
        "quality-director", "security-director"),
    "Tier 2 leads (18)": (
        "solution-architect", "api-architect", "frontend-lead",
        "backend-lead", "mobile-lead", "data-lead", "qa-lead",
        "security-lead", "devops-lead", "cloud-lead", "ai-lead",
        "ml-lead", "docs-lead", "dx-lead", "performance-lead",
        "accessibility-lead", "release-manager", "research-lead"),
    "Build frontend (7)": (
        "frontend-developer", "ui-engineer", "ux-engineer",
        "design-system-engineer", "animation-engineer",
        "form-engineer", "state-engineer"),
    "Build backend (9)": (
        "backend-developer", "api-developer", "auth-engineer",
        "payments-engineer", "queue-engineer", "realtime-engineer",
        "search-engineer", "email-engineer", "file-engineer"),
    "Data (6)": (
        "database-engineer", "cache-engineer", "migration-engineer",
        "analytics-engineer", "etl-engineer", "backup-engineer"),
    "Quality (9)": (
        "test-engineer", "e2e-engineer", "qa-tester", "code-reviewer",
        "refactor-engineer", "performance-engineer", "debugger",
        "build-fixer", "eval-engineer"),
    # SECURITY_AGENTS has 7 entries because it also holds
    # security-director, who is already counted in Tier 1 — the
    # plan's Security group is the 6 below it.
    "Security (6)": SECURITY_AGENTS[1:],
    "Ship + operate (8)": SHIP_AGENTS,
    "Docs + process (6)": DOCS_AGENTS + ("researcher",),
    "AI + product (6)": AI_AGENTS,
    "Stacks (40)": (
        "nextjs-specialist", "nextjs-rsc-specialist",
        "nextjs-testing-specialist", "nextjs-deploy-specialist",
        "react-vue-specialist", "react-vue-framework-specialist",
        "react-vue-testing-specialist", "react-vue-deploy-specialist",
        "node-specialist", "node-express-specialist",
        "node-testing-specialist", "node-deploy-specialist",
        "wordpress-specialist", "wordpress-theme-specialist",
        "wordpress-testing-specialist", "wordpress-deploy-specialist",
        "python-specialist", "python-django-specialist",
        "python-fastapi-specialist", "python-deploy-specialist",
        "go-specialist", "go-services-specialist",
        "go-cli-specialist", "go-deploy-specialist",
        "php-laravel-specialist", "php-laravel-framework-specialist",
        "php-laravel-testing-specialist",
        "php-laravel-deploy-specialist",
        "react-native-specialist",
        "react-native-framework-specialist",
        "react-native-testing-specialist",
        "react-native-deploy-specialist",
        "flutter-specialist", "flutter-framework-specialist",
        "flutter-testing-specialist", "flutter-deploy-specialist",
        "rust-specialist", "rust-systems-specialist",
        "rust-testing-specialist", "rust-deploy-specialist"),
}

# group maps to its target count and its member filenames. Note:
# release-notes.md was added in Phase 9 and stays listed in
# SHIP_TEMPLATES as a Phase 9 artefact, but section 12 groups it
# under docs + release, which is its natural home — so the Docker +
# CI + nginx group counts compose-override.md instead, and the
# docs + release group counts release-notes.md.
TEMPLATE_GROUPS = {
    "briefs + specs": (14, (
        "brief.md", "spec.md", "bug-report.md", "pr.md",
        "discovery-notes.md", "feasibility-report.md",
        "scope-statement.md", "user-story.md",
        "acceptance-criteria.md", "spike-report.md",
        "estimation-sheet.md", "risk-register.md",
        "stakeholder-map.md", "sprint-plan.md")),
    "ADRs + contracts": (12, (
        "adr.md", "api-contract.md", "data-contract.md",
        "service-contract.md", "sla.md", "error-contract.md",
        "auth-contract.md", "event-contract.md", "webhook-contract.md",
        "migration-contract.md", "interface-contract.md",
        "versioning-policy.md")),
    "modules + endpoints": (24, (
        "module.md", "api-endpoint.md", "crud-endpoint.md",
        "search-endpoint.md", "auth-endpoint.md",
        "webhook-endpoint.md", "file-upload-endpoint.md",
        "pagination-spec.md", "filter-spec.md", "error-response.md",
        "service-layer.md", "repository.md", "queue-job.md",
        "cron-job.md", "middleware-spec.md", "validator-spec.md",
        "dto-spec.md", "event-handler.md", "cache-layer.md",
        "rate-limit-spec.md", "background-worker.md",
        "api-versioning.md", "graphql-resolver.md",
        "websocket-channel.md")),
    "components + forms": (22, (
        "component.md", "form.md", "button.md", "input-field.md",
        "modal-dialog.md", "data-table.md", "card-layout.md",
        "navigation-bar.md", "sidebar-layout.md",
        "toast-notification.md", "loading-state.md", "empty-state.md",
        "error-boundary.md", "search-bar.md", "filter-panel.md",
        "pagination-controls.md", "tabs-panel.md", "accordion.md",
        "dropdown-menu.md", "date-picker.md", "file-input.md",
        "settings-form.md")),
    "data + migrations": (14, (
        "migration.md", "schema-design-doc.md", "seed-data.md",
        "index-plan.md", "query-plan.md", "data-export.md",
        "data-import.md", "etl-pipeline-doc.md", "backup-schedule.md",
        "data-retention.md", "audit-log-spec.md",
        "soft-delete-spec.md", "multi-tenant-spec.md",
        "data-dictionary.md")),
    "mobile screens": (12, MOBILE_TEMPLATES),
    "AI features": (10, AI_TEMPLATES),
    "tests + evals": (16, (
        "test-plan.md", "performance-budget.md", "unit-test-plan.md",
        "integration-test-plan.md", "e2e-test-plan.md",
        "contract-test-plan.md", "load-test-plan.md",
        "smoke-test-plan.md", "visual-regression-plan.md",
        "mutation-test-plan.md", "flaky-test-report.md",
        "coverage-report.md", "test-data-plan.md",
        "golden-run-record.md", "eval-report.md",
        "accessibility-test-plan.md")),
    "Docker + CI + nginx": (14, (
        "dockerfile.md", "docker-compose.md", "ci-workflow.md",
        "nginx-config.md", "deploy-checklist.md", "rollback-plan.md",
        "health-check.md", "monitoring-dashboard.md",
        "incident-runbook.md", "env-audit.md", "logging-config.md",
        "backup-restore.md", "on-call-handover.md",
        "compose-override.md")),
    "docs + release": (16, (
        "readme.md", "changelog.md", "release-notes.md",
        "user-guide-doc.md", "api-reference.md", "tutorial.md",
        "migration-guide-doc.md", "contribution-guide-doc.md",
        "code-of-conduct.md", "security-policy.md", "support-page.md",
        "faq-doc.md", "glossary-doc.md", "architecture-overview.md",
        "decision-log.md", "release-checklist.md")),
    "security + incidents": (10, (
        "threat-model.md", "pentest-runbook.md",
        "compliance-report.md", "supply-chain-record.md",
        "security-review.md", "auth-review.md", "secrets-policy.md",
        "incident-postmortem.md", "vulnerability-report.md",
        "data-breach-plan.md")),
    "memory + instincts": (6, (
        "session-summary.md", "project-memory.md", "instinct.md",
        "memory-search-result.md", "handover.md",
        "incident-memory.md")),
    "research + reports": (10, RESEARCH_TEMPLATES),
}
