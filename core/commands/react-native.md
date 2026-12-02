---
name: react-native
description: "Build one React Native screen the standard way: screen, navigation, state and data fetching; use it when the spec calls for a screen in React Native."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one React Native screen the standard way: screen, navigation, state and data fetching; use it when the spec calls for a screen in React Native.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:react-native-specialist | Owns the screen: navigation, screens, native modules. |
| 2 | skill:react-native-setup | Runs the screen flow with a test. |

## Inputs

- The spec section for the screen.
- The stack doc core/stacks/react-native.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: screen built — navigation, state, data fetching, test passes.
```

## Done means

- [ ] Navigation works from the screen's entry points.
- [ ] Offline state is handled, not ignored.
- [ ] A test covers the screen and it passes.
