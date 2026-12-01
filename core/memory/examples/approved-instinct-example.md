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

## Rule

This project deploys only via git pull on the server.

## Evidence

Session `.devpeak/memory/sessions/2026-12-01-deploy-fix.md`: a deploy copied
files to the server by hand, and the server kept serving the old build
because the copied files landed in the wrong directory. The fix was a git
pull on the server, which put the new build in the right place. The
correction was made twice in one week, so it became an instinct instead of
a reminder.

## Decision

Approved by the user on 2026-12-01: deploys go through git pull only, so
the server's history always shows what is live.
