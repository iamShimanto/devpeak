---
name: php-laravel
description: "Set up one Laravel feature the standard way: routes, controller, service, models and migration; use it when the spec calls for a feature in Laravel."
cost: medium
model_tier: default
group: build
---

## Purpose

Set up one Laravel feature the standard way: routes, controller, service, models and migration; use it when the spec calls for a feature in Laravel.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:php-laravel-specialist | Owns the feature: framework choice, service structure, data layer. |
| 2 | skill:laravel-setup | Runs the feature flow with a test. |

## Inputs

- The spec section for the feature.
- The stack doc core/stacks/php-laravel.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: Laravel feature set up — routes, controller, service, models, migration, test passes.
```

## Done means

- [ ] Controllers stay thin; rules live in services.
- [ ] The migration is forward-only and tested on a copy first.
- [ ] A test covers the feature and it passes.
