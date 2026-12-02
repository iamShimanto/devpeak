---
name: flutter
description: "Build one Flutter screen the standard way: widgets, state, navigation and data fetching; use it when the spec calls for a screen in Flutter."
cost: medium
model_tier: default
group: build
---

## Purpose

Build one Flutter screen the standard way: widgets, state, navigation and data fetching; use it when the spec calls for a screen in Flutter.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:flutter-specialist | Owns the screen: widget structure, state management, platform channels. |
| 2 | skill:flutter-setup | Runs the screen flow with a test. |

## Inputs

- The spec section for the screen.
- The stack doc core/stacks/flutter.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: screen built — widgets, state, navigation, data fetching, test passes.
```

## Done means

- [ ] Widgets are small and do one job each.
- [ ] State lives where the app expects it.
- [ ] A test covers the screen and it passes.
