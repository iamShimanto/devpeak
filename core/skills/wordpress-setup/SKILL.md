---
name: wordpress-setup
description: Set up one WordPress feature the standard way — content model, templates, hooks, and the theme-versus-plugin line — with a test; use it when the spec calls for a feature on a WordPress site.
invoked-by: model
cost: medium
---

## Purpose

A WordPress feature is a content model, a set of templates, and the hooks that carry its behaviour — and if any of those is missing, the feature is half built. This skill builds exactly one feature per run: its post type and fields, its templates, and its hooks, with a test that proves it behaves. If the spec lists three features, run it three times.

The decision that shapes everything is theme versus plugin: presentation lives in the theme, behaviour that must survive a theme change lives in a plugin, and nothing custom is ever edited into core files. Decide it first, write it down, and build to it.

## Inputs

- The approved spec section for this feature: the content it shows, what the editor can do, and what the visitor can do.
- The content model the lead has decided, or the content the feature needs if no model exists yet.
- The project's existing theme, plugins, and conventions, so the new feature fits the site instead of inventing its own.
- The theme-versus-plugin decision for this feature, if the lead has already made it.

## Steps

1. Read the spec section for the feature. Note what content it shows, what the editor must be able to do, and what happens when content is missing. If the content model is unclear, stop and raise it — do not store structured data in a free-text field to work around it.
2. Decide theme versus plugin, in writing, before building: presentation in the theme, behaviour that must survive a theme change in a plugin. Record the decision so a later reader can tell why each piece lives where it does.
3. Decide the content model: the post type, its taxonomies, and its fields. A field the editor cannot fill in without a developer is a field that is not finished.
4. Build the templates: one template per view, shared markup in template parts, and the query kept in the template or the hook that owns it. Do not copy a layout into every template.
5. Write the hooks and filters that carry the behaviour, in the plugin where they belong. Escape on output, sanitise on input — every value, every template, no exceptions.
6. Make the editor experience work: the fields are fillable, the blocks render, and the preview shows what the visitor will see.
7. Write the test for the feature, as the wordpress-testing-specialist defines 'tested': the templates render with realistic content, the hooks run and do what the spec says, and the empty and missing-content cases are seen working.
8. Run the tests on staging, with realistic content — long titles, empty fields, missing images — not one perfect post.
9. Hand the feature to code-review with the spec section, the theme-versus-plugin decision, and the test results attached. Do not merge, and do not start the next feature, until the review verdict is in.

## Outputs

- One complete feature: its content model, templates, and hooks.
- A written theme-versus-plugin decision for the feature, with the reason.
- A test covering the templates and hooks with realistic content, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The behaviour can live in the theme, it is faster | A theme change takes the behaviour down with it, and the next person cannot tell why the site broke |
| Core can be patched just this once | The patch is lost on the next update, and it hides the real change from every review |
| Escaping can be added later | A template that prints raw user data is a security hole, not a draft |
| One perfect post proves the template | Editors publish long titles, empty fields, and missing images — the template must be proven against those too |

## Red flags

- Custom code lives in core files, or core files were copied into the theme.
- Behaviour that must survive a theme change lives in the theme.
- A template prints raw user data without escaping.
- Structured data is stored in a free-text field.
- A template was tested with one perfect post only.
- Shared markup is copied between templates instead of living in a template part.

## Golden run

- **Brief/input:** the spec asks for a feature that lists events — a custom post type with a date field, an archive template, and a single template — with the date shown on both and an empty state when no events exist.
- **Expected output shape:** a post type with its fields, two templates sharing a template part, the behaviour in a plugin, escaped output everywhere, and a test covering the archive, the single view, and the empty state with realistic content.
- **Pass criteria:** the templates render, the empty state has been seen working, the theme-versus-plugin decision is written down with its reason, output is escaped, and all tests pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1440 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The feature matches the spec: the right content, the right templates, the right editor experience.
- [ ] The theme-versus-plugin decision is written down with the reason.
- [ ] One template per view, shared markup in template parts.
- [ ] Output is escaped and input is sanitised, every value, every template.
- [ ] The feature's test covers the templates and hooks with realistic content, and all tests pass.
- [ ] The feature was proven on staging with realistic content, not one perfect post.
- [ ] No core file was edited or copied.
- [ ] The feature has been handed to code-review and not merged before its verdict.
