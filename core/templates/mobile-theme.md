<!--
When to use: for the app's theme — copy it, list the tokens once, and make dark mode a second palette of the same tokens.
When not to use: for a single-screen prototype; the theme is written when the second screen arrives.
-->

# Theme — <app>

## Tokens

| Token | Light | Dark |
| --- | --- | --- |
| <colour / size / space> | <value> | <value> |

- One name per value; no value used twice under two names.

## Rules

- No colour or size is hard-coded in a screen — every screen reads the theme.
- Dark mode is a second palette of the same tokens, not a second theme.
- The largest text size must hold on every screen.

## Check

- [ ] No hard-coded colour or size remains in any screen.
- [ ] Dark mode is readable on every screen.
- [ ] Nothing clips at the largest text size.
