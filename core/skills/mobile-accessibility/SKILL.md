---
name: mobile-accessibility
description: Make the app usable by everyone — labels a screen reader can read, contrast a low-vision user can see, and text that survives enlargement; use it when a screen ships, not after.
invoked-by: both
cost: medium
---

## Purpose

Accessibility on a phone is not a feature; it is the app working. A button with no label is a button a blind user cannot find; text that breaks when enlarged is text a low-vision user cannot read; a colour-only error is an error a colour-blind user cannot see. Mobile-accessibility checks all three before the screen ships, because after the screen ships the fix is a rebuild.

The check is done with the tools the users use: VoiceOver and TalkBack on, the font enlarged, the contrast checked against the numbers — not by looking at the screen and deciding it looks fine.

## Inputs

- The screens to check, and the interactive elements on each one.
- The text sizes the app must survive, and the contrast numbers it must meet.
- The screen reader to test with: VoiceOver or TalkBack.
- The design tokens, so a fix lands in the theme and not in one screen.

## Steps

1. Label every interactive element from the mobile-screen template's accessibility section: a name a screen reader can read, and a role it can announce.
2. Check contrast against the numbers, not by eye: text against its background, and the error state without relying on colour alone.
3. Enlarge the text to the largest size and watch every screen: nothing clipped, nothing overlapping, nothing unreachable.
4. Drive the app with the screen reader on: every screen reachable, every action announced, and the focus order matching the visual order.
5. Fix what fails in the theme — the mobile-theming skill owns the tokens — so the fix reaches every screen, not one.
6. Record the result: what was checked, what failed, and what was fixed, in the project.

## Outputs

- Screens with labels, roles, and focus order a screen reader can use.
- Contrast that meets the numbers, and errors that do not rely on colour.
- Text that survives enlargement on every screen.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Accessibility can be added after launch." | Accessibility added after launch is a rebuild of every screen; it is checked before the screen ships, when the fix is cheap. |
| "It looks fine to me, so it is fine." | Looking fine to a sighted developer is not the test; the test is a screen reader, enlarged text, and the contrast numbers. |
| "Only a few users need it." | A few users is still users — and a broken screen for them is a broken app, full stop. |

## Red flags

- An interactive element with no label or no role.
- Contrast below the numbers, or an error shown by colour alone.
- Text that clips or overlaps when enlarged.
- A screen the screen reader cannot reach, or a focus order that jumps.
- A fix made in one screen instead of the theme.

## Golden run

- **Input:** A loans list screen and a loan application form, checked with VoiceOver, enlarged text, and the contrast numbers.
- **Expected output:** Every element labelled with a role, contrast meeting the numbers, no clipping at the largest text size, and the screen reader reaching every action in order.
- **Pass criteria:** The screen reader completes the apply flow, nothing clips at the largest size, and contrast meets the numbers.
- **Cost:** medium — labels, contrast check, enlargement check, and a screen-reader pass.
- **Context:** ~975 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Every interactive element has a label and a role.
- [ ] Contrast meets the numbers on text and on errors.
- [ ] Nothing clips or overlaps at the largest text size.
- [ ] The screen reader reaches every screen and every action, in order.
- [ ] Fixes landed in the theme, not in one screen.
- [ ] The result is recorded in the project.
