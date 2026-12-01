<!--
When to use: after every change and every deploy — a fast surface check that the thing still works at all.
When not to use: do not use it as a substitute for real tests, and never let a smoke test grow into a full regression suite.
-->

# Smoke test plan: <Service or release>

This plan defines one smoke test: the surface checks, the order they run in, and what a failure means.

## Scope

- Service: <name> — environment: <e.g. staging, then production after deploy>.
- Runs: <e.g. after every deploy, and on a schedule — every <n> minutes>.
- Runtime target: <e.g. under 2 minutes> — a smoke test that takes longer is not a smoke test.

## Checks

Run in this order — stop at the first failure, and report which check failed.

| # | Check | How | Pass |
| - | ----- | --- | ---- |
| 1 | <e.g. health endpoint> | `GET <url>/health` | <200, `"status": "ok"`> |
| 2 | <e.g. home page loads> | `GET <url>/` | <200, no 5xx, page renders> |
| 3 | <e.g. login works> | <sign in with the smoke-test account> | <redirect to the dashboard> |
| 4 | <e.g. main list loads> | `GET <url>/<page>` | <200, rows render> |
| 5 | <e.g. one write works> | <create a test item, then delete it> | <201 then 204, no leftovers> |
| 6 | <e.g. no console errors> | <browser console during the run> | <zero errors> |

- The smoke-test account is: <e.g. `smoke@<domain>`> — it owns nothing real and its data is cleaned up by the test.

## What failing means

- Check 1 fails: <the service is down — treat as an incident, do not deploy further>.
- Check 2–3 fail: <the app is up but broken — roll back if this follows a deploy>.
- Check 4–5 fail: <a feature is broken — roll back if it worked before the deploy, otherwise block the release>.
- Check 6 fails: <a new console error — investigate before the next deploy, do not ship over it>.
- Any failure: <the deploy is not declared done, and the on-call engineer is told>.

## Automation

- Runner: <e.g. the smoke-check script at `<path>`, or the CI job `<name>`>.
- Alert: <where a failure goes, e.g. `#<channel>`> — within <n> minutes of the run.
- History: <where past runs are recorded, e.g. the deploy checklist for the release>.

## Maintenance

- A check is added when: <a new surface becomes critical — the home page, the login, the main flow>.
- A check is removed when: <the surface it covers no longer exists — removed in the same change>.
- Last review: <date> — checks added or removed: <list, or "none">.
