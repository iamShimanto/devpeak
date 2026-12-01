---
name: responsive-fix
description: Find and fix a responsive or layout break — reproduce it at the failing width, fix the layout rather than adding a per-device hack, and verify at mobile, tablet, and desktop widths; use it when a page or component breaks at some screen size.
invoked-by: both
cost: low
---

## Purpose

A layout that breaks at one width is telling you the layout is wrong, not that the device is wrong. This skill fixes responsive breaks by reproducing the failure first, finding the layout decision that causes it, and fixing that decision — so the fix holds at every width, not just the one that was reported. A fix that targets one device is a patch that the next device will break again.

One break per run. A report that lists five broken screens is five separate failures with five separate causes, and fixing them together means none of them gets verified properly. Run this skill once per break, and verify each fix at every width before moving to the next.

The work is not done when the reported width looks right. It is done when the layout is right at mobile, tablet, and desktop widths, and when the same break cannot come back from a slightly longer label or a slightly narrower window.

## Inputs

- The report of the break: which page or component, at which width, and what goes wrong — overflow, clipping, overlap, a control that cannot be reached, or content that disappears.
- The page or component's code, and the layout decisions it makes — its grid, flex rules, widths, and breakpoints.
- The project's responsive conventions: its breakpoints, its layout components, and how other pages handle the same situation.
- A way to reproduce the break: the real page in a browser at the failing width, not a screenshot alone.

## Steps

1. Read the report and reproduce the break yourself in a browser at the reported width. If you cannot reproduce it, say so and stop — do not fix a break you have not seen.
2. Note exactly what fails: horizontal overflow, text clipped or overlapping, a button pushed off-screen, a control unreachable by keyboard, or content that vanishes. Write down the width where it starts failing.
3. Find the layout decision that causes it: a fixed width that is too wide, a flex row that never wraps, a grid with too many columns for the space, an image without a size limit, or text that cannot break. The cause is a layout rule, not a device.
4. Check how the project's other pages handle the same situation. If a working pattern exists, use it — the fix should make this page consistent with the rest of the product, not invent a new pattern.
5. Fix the layout decision itself: let the row wrap, let the grid drop a column, let the content size itself to the space, or let the text break. Do not add a rule that targets one width or one device to hide the symptom.
6. If the fix needs a new shared layout piece — a wrapping row, a responsive grid, a container that handles overflow — build it as a reusable component with build-component rather than copying the fix into one page.
7. Re-check the page at the width that failed, then at the widths either side of it. A fix that only works at exactly the reported width is a patch, not a fix.
8. Verify at the full set: a mobile width, a tablet width, and a desktop width. Check for horizontal scrolling at each, check that every control is reachable by keyboard, and check that text is never clipped or overlapping.
9. Stress the fix: a longer label, a longer name, a narrower window than the reported one, and the browser's text zoom turned up. If any of those re-breaks the layout, the underlying decision is still wrong — go back to step 5.
10. Run the project's lint and type checks on the changed files, fix what they flag, and hand the fix to code-review with the report, the width range it failed at, and the widths you verified. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.

## Outputs

- One layout break fixed at its cause, not hidden behind a per-device rule.
- Verification at mobile, tablet, and desktop widths, with no horizontal scrolling, clipping, or overlap at any of them.
- A reusable layout piece instead of a one-off patch, where the fix called for one.
- A handoff to code-review, with the failing width range and the verified widths.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "It only breaks on one phone, so I will target that width." | The next phone, the next window size, or the next longer label breaks it again. A fix that names a device is a patch with an expiry date. |
| "The screenshot shows the problem, so I do not need to reproduce it." | A screenshot shows one moment at one width. Without reproducing it, you cannot tell whether your fix changed anything — or broke a neighbouring width. |
| "Hiding the overflow fixes it." | Hiding overflow hides the symptom and the content with it. The user still cannot reach what was clipped. |
| "Desktop is fine, so the break is a mobile problem." | The layout is one layout. A rule that fails at a narrow width is a wrong rule, and it will fail again wherever the space gets tight. |
| "I will check the other widths after it merges." | After it merges is after users see it. Verification at every width happens before review, not after shipping. |

## Red flags

- The fix mentions a specific device, screen size, or operating system by name.
- The fix hides overflow, clips text, or sets content to not display at a width.
- The break was "fixed" without anyone reproducing it first.
- The fix was verified at exactly one width — the reported one.
- A neighbouring width, or a longer label, re-breaks the layout.
- The same break exists on another page, and each page got its own different fix.

## Golden run

- **Brief:** a dashboard header with a title, a search field, and three action buttons overflows horizontally at 360px — the buttons are pushed off-screen and cannot be reached.
- **Expected output shape:** one layout change that lets the header wrap or stack at narrow widths, verified at 360px, 768px, and 1280px, with a note of the failing width range and the layout rule that changed.
- **Pass criteria:** no horizontal scrolling at any of the three widths; every button reachable by keyboard at every width; a longer title does not re-break the layout; the change follows the project's existing responsive conventions; lint and type checks pass.
- **Cost:** low — one layout break, one fix, three widths verified.
- **Context:** ~1917 tokens to load the full skill; ~60 tokens descriptions-first.

## Done means

- [ ] The break was reproduced in a browser before any fix was attempted.
- [ ] The cause was identified as a layout decision, not a device.
- [ ] The fix changes the layout decision; it does not target one width or device.
- [ ] The fix follows the project's existing responsive conventions or reuses a shared layout piece.
- [ ] The reported width now renders correctly, and so do the widths either side of it.
- [ ] Mobile, tablet, and desktop widths were all verified: no horizontal scrolling, no clipping, no overlap.
- [ ] Every control is reachable by keyboard at every verified width.
- [ ] A longer label or a narrower window does not re-break the layout.
- [ ] Lint and type checks pass, and the fix has been handed to code-review with the failing range and verified widths.
- [ ] Exactly one break was fixed in this run.
