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
    "load-test", "disaster-recovery")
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

# Template groups (plan section 12): 13 groups, 180 in total. Each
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
