---
name: mobile-theming
description: Build the app's theme once — tokens for colour, type, and spacing, with dark mode — so a fix lands everywhere; use it when the app gains a second screen or a dark mode.
invoked-by: both
cost: low
---

## Purpose

A theme is the decision made once instead of on every screen: the colours, the type sizes, the spacing — and dark mode, which is a second theme, not an afterthought. Mobile-theming builds the theme from tokens, so a colour fixed in the theme is fixed on every screen, and a colour fixed on one screen is a colour that will be wrong on the next.

Dark mode is where a missing theme shows first: a screen with hard-coded colours is a screen that is unreadable in the dark. Tokens are the only way dark mode works everywhere at once.

## Inputs

- The design tokens: colours, type sizes, spacing, and radii.
- The dark-mode palette, and the rule for when it applies.
- The screens that exist, and the hard-coded values hiding in them.
- The design system the project uses, if one exists.

## Steps

1. Collect the tokens from the mobile-theme template: one name per colour, per size, per space — and no value used twice under two names.
2. Build the theme from the tokens, with the dark-mode palette as a second set of the same tokens, not a second theme.
3. Replace the hard-coded values in the existing screens with tokens, one screen at a time, and watch each screen after the change.
4. Check the dark mode on every screen: text readable, errors visible, and nothing relying on colour alone.
5. Check the largest text size against the theme: the tokens must hold when the type scales.
6. Record the theme in the project, and name it the only place a colour or a size is decided.

## Outputs

- A theme built from tokens, with a dark-mode palette.
- Screens using tokens, with no hard-coded colours or sizes left.
- Dark mode checked on every screen.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Hard-coding one colour is faster." | One hard-coded colour is faster until the second screen copies it, and then the theme is two colours that disagree; the token is the fast version. |
| "Dark mode can be added later." | Dark mode added later is every screen revisited; the tokens carry both palettes from the start. |
| "The theme can live in each screen." | A theme in each screen is no theme at all; the theme is one place, and every screen reads from it. |

## Red flags

- A colour or a size hard-coded in a screen.
- Dark mode that works on some screens and not others.
- Two tokens for the same value, or one token for two values.
- Text that breaks at the largest size because the theme assumed one size.
- No single place where the theme lives.

## Golden run

- **Input:** A loans app with three screens, hard-coded colours, and no dark mode.
- **Expected output:** A token theme with a dark-mode palette, all three screens on tokens, and dark mode readable on every screen.
- **Pass criteria:** No hard-coded colour or size remains, dark mode is readable everywhere, and the largest text size holds.
- **Cost:** low — tokens, theme, dark mode, and the screen-by-screen swap.
- **Context:** ~890 tokens to load the full skill; ~42 tokens descriptions-first.

## Done means

- [ ] The theme is built from tokens, one name per value.
- [ ] The dark-mode palette uses the same tokens.
- [ ] No hard-coded colour or size remains in any screen.
- [ ] Dark mode is readable on every screen.
- [ ] The largest text size holds on every screen.
- [ ] The theme came from the mobile-theme template.
