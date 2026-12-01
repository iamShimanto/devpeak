<!--
When to use: proposing one behaviour rule learned from a correction — one file per instinct, in .devpeak/memory/instincts/<status>/.
When not to use: for a fact (that is project-memory); for a rule with no evidence behind it; for more than one rule in a file.
-->

---
id: <inst-YYYYMMDD-nnn>
rule: "<the rule, in one sentence — testable>"
status: <pending | approved | rejected>
proposed-by: <agent name or user>
proposed-date: <YYYY-MM-DD>
decided-by: <user, once decided; ~ while pending>
decided-date: <YYYY-MM-DD, once decided; ~ while pending>
applies-to: <one tag: deploy, auth, testing, database, api, frontend, or a stack name>
supersedes: <an instinct id, or ~ when none>
---

## Rule

<the rule, in one sentence — the same text as the frontmatter `rule`>

## Evidence

<the correction it came from: what happened, where, when — with a session-file or file-path reference>

## Decision

<while pending: "Awaiting the user's approval."
once decided: who decided, when, and why — one or two sentences>
