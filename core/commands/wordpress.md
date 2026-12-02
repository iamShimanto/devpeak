---
name: wordpress
description: "Set up one WordPress feature the standard way: content model, templates, hooks and the theme-versus-plugin line; use it when the spec calls for a feature on a WordPress site."
cost: medium
model_tier: default
group: build
---

## Purpose

Set up one WordPress feature the standard way: content model, templates, hooks and the theme-versus-plugin line; use it when the spec calls for a feature on a WordPress site.

Run this command when the user names it. Follow the chain in order; each step hands its output to the next. Do not skip a step, and do not merge before the chain's review step, where the chain has one.

## Chain

| Step | Who | Does what |
| --- | --- | --- |
| 1 | agent:wordpress-specialist | Owns the feature: content model, theme versus plugin, hooks and filters. |
| 2 | skill:wordpress-setup | Runs the feature flow with a test. |

## Inputs

- The spec section for the feature.
- The stack doc core/stacks/wordpress.md.

## Done output

When the run finishes, print exactly this shape — no silent runs:

```text
Done: WordPress feature set up — content model, templates, hooks, test passes.
```

## Done means

- [ ] The theme-versus-plugin line is decided and written down.
- [ ] Templates render the content model correctly.
- [ ] A test covers the feature and it passes.
