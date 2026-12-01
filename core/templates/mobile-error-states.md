<!--
When to use: for a screen's failure modes — copy it, name the message and the retry for each one, and test them all.
When not to use: for a screen with no failure mode; every screen that fetches, writes, or loads has at least one.
-->

# Error states — <screen>

## Failure modes

| Mode | Message | Retry |
| --- | --- | --- |
| No connection | <what happened, and what to do> | <one tap, same call again> |
| Server error | <what happened, and what to do> | <one tap, same call again> |
| Timeout | <what happened, and what to do> | <one tap, same call again> |
| Empty data | <what the screen is for, and the first action> | <the first action> |

## Rules

- No message shows a code or a stack trace.
- Every retry runs the same call again, with a loading state.
- The empty state offers the first action, never a blank screen.

## Crash

- Reported: <how the crash reaches the team, with the screen and the steps>
- The user is told: <the message>

## Test

- [ ] Offline, server error, empty, and timeout — each with its retry.
