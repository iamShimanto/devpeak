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
