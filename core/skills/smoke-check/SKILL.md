---
name: smoke-check
description: Check a change or a deploy still works at the surface — health endpoint, main pages load, login works, no console errors; use it after every change and every deploy.
invoked-by: both
cost: low
---

## Purpose

A smoke check is the fastest proof a change or deploy did not break the obvious: the app answers, main pages load, a user can sign in, the console is clean. It runs in minutes and catches catastrophic failures — the app that does not start, the blank page, the login rejecting everyone — before a user finds them. It is not a substitute for the full suite: it proves the surface is alive, not that every behaviour is correct. Its value is speed.

## Inputs

- The change or deploy under check, and where it runs.
- The health endpoint and main pages.
- A test account that can sign in.
- The QA tester, or the change's author.

## Steps

1. Check the health endpoint first. It must answer quickly with the healthy response. If it does not answer, stop — nothing else matters until the app is alive.
2. Load each main page: home, lists, key detail. Each must render content, no blank screen, error page, or endless loading.
3. Sign in with the test account, then sign out. Login must work, the signed-in state must show, sign-out must return to signed-out.
4. Perform the one core action — create, list, or open the main record — and confirm it works at the surface.
5. Open the browser console on every page checked. No errors allowed. Old warnings are noted; new errors are blocking.
6. If anything could not be run, say so plainly instead of marking it passed. An unrun check is not a pass.
7. Record the result: checked, passed, failed, and the build or deploy. No record means no proof the deploy was checked.
8. If anything fails, stop the rollout and hand the failure to the owning specialist with page, error, and build.

## Outputs

- A smoke-check result: each item passed, failed, or unrun.
- New console errors, if any, with their page.
- A stop-or-go call, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The full suite passed, so the surface is fine." | The suite runs on test doubles; the deployed app can still fail to start or sign a user in. |
| "Home page loads — the rest is probably fine." | The home page rarely breaks; the break is on a list, a detail, or login. |
| "Console errors are just noise." | A new console error is a real failure; ignoring it teaches the team to ignore the console. |

## Red flags

- The health endpoint is unchecked, or unhealthy and the rollout continues.
- A main page was skipped, or an unrun item was marked passed.
- Login was untested, or tested with a real user account.
- A new console error was found and the rollout went ahead.
- No record of which build it ran against.

## Golden run

- **Input:** a fresh deploy of the loans app to staging, with health endpoint, home page, loans list, loan detail, and a test account.
- **Expected output:** health answering healthy, four pages loading, login and logout working, core action working, zero console errors, a recorded result naming the build.
- **Pass criteria:** every item was run, every item passed, record names the build.
- **Cost:** low — a few minutes, local or staging, no external calls.
- **Context:** ~971 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] Health endpoint checked first, answered healthy.
- [ ] Every main page loaded and rendered content.
- [ ] Login and logout tested with a test account.
- [ ] Core action performed at the surface and worked.
- [ ] Console checked on every page, zero new errors.
- [ ] Every item was run — nothing unrun marked passed.
- [ ] Result recorded against the exact build or deploy.
- [ ] Any failure stopped the rollout, went to the owning specialist.
- [ ] No real user account was used.
