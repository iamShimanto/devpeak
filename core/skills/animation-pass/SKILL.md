---
name: animation-pass
description: Run one motion pass over finished UI — transitions, micro-interactions, reduced-motion support, and animation performance — fixing findings in place; use it when the UI is built and its motion needs checking before it ships.
invoked-by: model
cost: low
---

## Purpose

Motion is the part of the interface people feel before they can name it. A transition that is too slow makes the app feel broken; one that is too fast feels like a glitch; a spinner that never stops, a list that jumps when it loads, or a hover effect that lags on a slow phone all tell the user the product is unfinished, even when every feature works. This skill runs one motion pass over finished UI: every transition, every micro-interaction, and every animated state, checked for timing, purpose, and performance — and fixed in place.

A motion pass is not a redesign and not a new component. build-component builds one component, including any motion it needs when it is created. animation-pass comes after the UI is finished and looks at the motion that is already there: is each animation doing a job, does it run at a speed a user can follow, does it respect the user's reduced-motion setting, and does it animate cheaply? Findings are fixed where they sit — a duration changed, a transform swapped in, a needless animation removed — not rebuilt as a new piece.

The same finished-versus-new line separates this skill from design-system. design-system defines the motion tokens — the durations, easing curves, and the rules for when motion is used — as part of the whole token system. animation-pass checks the finished UI against those tokens: an animation that ignores the token, or a token that produces a bad result in practice, is a finding of this pass, not a reason to redefine the system mid-pass.

One pass, one surface at a time. A pass over the whole app at once finds everything and fixes nothing; a pass over one flow, fixed in place, leaves that flow genuinely better.

## Inputs

- The finished UI to pass over: the flow or set of screens, running in a real browser.
- The project's motion tokens, if design-system has defined them: durations, easing, and when motion is used.
- The list of animated states: transitions, hover and press states, loading states, dialogs, menus, list changes.
- A slow device or throttled browser, so performance is judged where it hurts, not on a fast machine.
- The reduced-motion setting, to check the UI with motion turned down.
- The spec or design for the flow, so an animation can be judged against what it was meant to do.

## Steps

1. List every animation on the surface: page transitions, hover and press states, loading indicators, dialogs, menus, toasts, and list insertions or removals.
2. Watch each one in a real browser and ask what job it does: does it show where something came from, confirm an action, or guide attention — or does it move for its own sake?
3. Check timing: transitions a user must wait for stay short, usually well under half a second; a loading state never spins without progress or a way out.
4. Check reduced motion: with the reduced-motion setting on, movement stops or becomes a simple fade, and nothing essential is conveyed by motion alone.
5. Check that nothing moves unexpectedly: content does not jump when data loads, a list does not shift under the user's finger, and a dialog does not slide in from a surprising direction.
6. Check performance in a throttled browser: animations stay smooth, with no stutter on a slow phone. Anything that stutters is a finding, even if it is smooth on a fast machine.
7. Check what is being animated: transform and opacity only, never layout properties such as width, height, top, or margin, which force the browser to re-lay out the page on every frame.
8. Check micro-interactions give feedback: a pressed button shows it was pressed, a saved form confirms it saved, a failed action says so — immediately, not after a delay.
9. Fix findings in place: change the duration, swap a layout animation for a transform, remove an animation that does no job, wire the reduced-motion fallback. Do not rebuild the component to fix its motion.
10. Re-run the pass over the same surface after the fixes, on the throttled browser and with reduced motion on, and record what changed. Hand the pass to code-review with the before-and-after timings.

## Outputs

- A findings list for the surface: each animation, what it does wrong, and the fix applied in place.
- Timing notes: durations before and after, for every animation that changed.
- A reduced-motion check: the surface with motion turned down, and any animation that still moves.
- A performance check: smooth on a throttled browser, with no layout-property animation left.
- A handoff to code-review with the before-and-after timings.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| Motion is polish, it can wait until after launch | After launch the laggy transition is the first thing users feel, and it is filed as a bug, not as polish |
| It is smooth on my machine, so it is fine | A fast machine hides stutter that a slow phone shows on the first screen |
| Animating width is easier than a transform | Easier to write, slower on every frame; the user pays the cost on every interaction |
| Reduced motion is an edge case | It is a user setting, not an edge case — ignoring it means animating at people who asked not to be |
| Every element needs a little motion | Motion that does no job is noise; it trains users to ignore the motion that does matter |

## Red flags

- An animation uses a layout property — width, height, top, margin — instead of transform or opacity.
- A transition is slow enough that the user waits on it, or a loading state spins with no progress.
- Content jumps or shifts when data loads, or a list moves under the user's finger.
- Reduced motion is ignored: the UI keeps moving with the setting on.
- A pressed button, a saved form, or a failed action gives no immediate feedback.
- An animation stutters on a throttled browser or a slow phone.
- Motion is added to an element that does not need it, distracting from the action that does.

## Golden run

- **Input:** the finished loans dashboard — filter changes, a loan status change, a toast on save, and a dialog for loan details, with the project's motion tokens.
- **Expected output:** a findings list with fixes applied in place, before-and-after timings, a reduced-motion check, and a performance check on a throttled browser.
- **Pass criteria:** every animation uses transform or opacity only, all timings are short and purposeful, reduced motion is respected, and nothing stutters throttled.
- **Cost:** low — one surface, one pass, fixes in place.
- **Context:** ~1907 tokens to load the full skill; ~56 tokens descriptions-first.

## Done means

- [ ] Every animation on the surface was listed and watched in a real browser.
- [ ] Every animation does a job: shows origin, confirms an action, or guides attention.
- [ ] Timings are short; no user waits on a transition and no loader spins without progress.
- [ ] Reduced motion is respected: movement stops or becomes a simple fade.
- [ ] Nothing jumps or shifts when data loads; lists stay still under the user's finger.
- [ ] Animations are smooth on a throttled browser and a slow phone.
- [ ] Only transform and opacity are animated; no layout property is animated.
- [ ] Every press, save, and failure gives immediate feedback.
- [ ] Findings were fixed in place, not by rebuilding components.
- [ ] The pass was re-run after the fixes, with timings recorded for review.
