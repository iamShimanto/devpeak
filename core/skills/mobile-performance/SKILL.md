---
name: mobile-performance
description: Make the app fast on a slow phone — startup time, list scrolling, memory, and battery, measured on a real device; use it when the app feels slow or before a release.
invoked-by: both
cost: medium
---

## Purpose

A phone is not a laptop: the processor is slower, the memory is smaller, and the battery is the user's. Mobile-performance measures the app on a real device — how long it takes to open, how smooth a list scrolls, how much memory it holds — and fixes what the numbers say, not what the developer feels.

The budget is written before the measuring starts. A startup time with no budget is a startup time that grows one release at a time until the user notices, and by then the fix is a rewrite.

## Inputs

- The budget: startup time, list scroll smoothness, memory ceiling, and battery cost.
- The device to measure on — the slowest device the project supports, not the fastest.
- The screens and lists that matter most to the user.
- The last measurement, so the new one can be compared.

## Steps

1. Write the budget from the mobile-test-plan template's performance section: a number for startup, a number for scroll, a ceiling for memory.
2. Measure on the slowest supported device, not the developer's phone — the fastest phone hides the problem.
3. Find the worst offender first: the list that renders too much, the image that is too large, the startup work that can wait.
4. Fix in order of the numbers: virtualise the long list, shrink the images, defer the startup work that is not needed for the first screen.
5. Measure again on the same device and compare with the last measurement — the improvement is a number, not a feeling.
6. Record the measurement in the project, and make the budget a release gate: a release that breaks the budget does not ship.

## Outputs

- A performance budget with numbers for startup, scroll, and memory.
- A measurement on the slowest supported device, before and after the fix.
- A budget enforced as a release gate.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It is fast on my phone." | Your phone is the fastest phone the app will ever run on; the budget is measured on the slowest device the project supports. |
| "Performance can be tuned after launch." | Performance tuned after launch is a rewrite; the budget is written before the measuring starts, and the release respects it. |
| "Users will not notice a slow list." | Users notice a slow list the first time they scroll it, and they notice it every time after; smoothness is the feature. |

## Red flags

- No budget — performance judged by feeling.
- Measured only on the developer's phone.
- A long list that renders every row at once.
- Images shipped at full size, or startup work that blocks the first screen.
- A measurement that was never recorded, so the next release cannot be compared.

## Golden run

- **Input:** A loans app with a 500-loan list that stutters, a 2.5-second startup, and a budget of 60fps scrolling and 1.5-second startup.
- **Expected output:** A virtualised list scrolling at 60fps, startup at 1.2 seconds after deferring the non-essential work, and the measurement recorded.
- **Pass criteria:** The list scrolls smoothly on the slowest supported device, startup is inside the budget, and the budget is now a release gate.
- **Cost:** medium — budget, measurement, fixes, and a re-measurement on the slow device.
- **Context:** ~964 tokens to load the full skill; ~41 tokens descriptions-first.

## Done means

- [ ] The budget has numbers for startup, scroll, and memory.
- [ ] The measurement ran on the slowest supported device.
- [ ] The worst offender was fixed first, by the numbers.
- [ ] The re-measurement is inside the budget, and it is recorded.
- [ ] The budget is a release gate.
- [ ] The plan came from the mobile-test-plan template.
