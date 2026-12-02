---
name: mobile
description: "Build one mobile screen the standard way, in the project's mobile stack: navigation, state and data fetching, with a test; use it when the spec calls for a screen in the mobile app."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one mobile screen the standard way, in the project's mobile stack: navigation, state and data fetching, with a test; use it when the spec calls for a screen in the mobile app.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:react-native-specialist | Builds the screen when the stack is React Native. |
| 2 | skill:react-native-setup | Runs the screen flow for React Native. |
| 3 | agent:flutter-specialist | Builds the screen when the stack is Flutter. |
| 4 | skill:flutter-setup | Runs the screen flow for Flutter. |
| 5 | skill:mobile-screen | Builds the screen: layout, states, data, and test. |
| 6 | skill:mobile-nav | Checks the screen against the navigation map. |
| 7 | skill:mobile-state | Wires the screen's state: local, server, persisted. |
| 8 | skill:mobile-testing | Proves the screen in every state, with the offline path. |

## Inputs

- The spec section for the screen.
- The project's mobile stack: React Native or Flutter.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: screen built in the project's mobile stack — navigation, state, data fetching, test passes.
```

## Done means

- [ ] The screen is built in the stack the project chose, not both.
- [ ] Navigation, state and data fetching all work.
- [ ] A test covers the screen and it passes.
