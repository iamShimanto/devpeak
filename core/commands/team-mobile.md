---
name: team-mobile
description: Run the mobile crew for one screen: the specialists for the project's mobile stack build it, navigation and offline included; use it when a feature ships in the mobile app.
cost: medium
model_tier: default
group: team
---

## Purpose

Run the mobile crew for one screen: the specialists for the project's mobile stack build it, navigation and offline included; use it when a feature ships in the mobile app.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:react-native-specialist | Builds the screen when the stack is React Native. |
| 2 | skill:react-native-setup | Runs the screen flow for React Native. |
| 3 | agent:flutter-specialist | Builds the screen when the stack is Flutter. |
| 4 | skill:flutter-setup | Runs the screen flow for Flutter. |

## Inputs

- The spec section for the screen.
- The project's mobile stack: React Native or Flutter.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: mobile crew finished — screen built in the project's mobile stack, test passes, handed to review.
```

## Done means

- [ ] The screen is built in the stack the project chose.
- [ ] Navigation and offline state work.
- [ ] A test covers the screen and it passes.
