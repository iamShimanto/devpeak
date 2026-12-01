---
name: visual-regression
description: Catch real layout changes with screenshot and pixel-diff testing — baselines, thresholds, and masked regions, reviewed before any baseline moves; use it when a UI change must be proven to look the same, or to look different only where intended.
invoked-by: both
cost: medium
---

## Purpose

A page can pass every functional test and still look broken: a shifted column, a wrapped heading, a button pushed off-screen by a longer label, a table that overflows on a narrow viewport. Functional tests assert what the page does; they never look at it. Visual regression testing takes a screenshot of the page as rendered, compares it pixel by pixel against an approved baseline, and reports exactly which regions changed — so a layout break is caught in CI instead of by a user.

A diff is a question, not a verdict. Some changes are intended — a new column, a redesigned card — and some are accidents — a one-pixel shift from a font change, a chart that moved because its data grew. This skill separates the two: every diff is reviewed, intended changes update the baseline with a named reason, and accidental changes go back as a fix. A baseline is never updated just to make CI green.

The neighbours draw the boundary of this skill. e2e-test proves a journey works — sign in, create a loan, see it listed — while this skill proves the same journey looks right at each step; a journey that works on a broken layout still fails here. a11y-check audits whether a page is usable by everyone — keyboard path, labels, contrast — while this skill checks rendered pixels; a page can be accessible and misaligned, or pixel-perfect and unusable, and each skill catches only its own half. snapshot-test compares serialised output — the DOM or a component tree as text — while this skill compares rendered pixels; a DOM change with no visual effect passes here and fails there, and a font or spacing change with no DOM change fails here and passes there.

## Inputs

- The page or component to capture, and its route or story.
- The approved baseline screenshots, and where they are stored.
- The viewport sizes to capture: desktop 1440px and mobile 390px at minimum.
- The diff threshold: the maximum changed-pixel share that still passes, usually 0.1%.
- The masked regions: dates, times, balances, and any live data that changes between runs.
- The visual-regression plan from core/templates/visual-regression-plan.md.

## Steps

1. Fill in the visual-regression plan: pages, viewports, threshold, masked regions, and who approves a baseline change.
2. Capture the baseline on a clean run: the app running, seed data loaded, the page settled — no loading spinner, no skeleton — before the screenshot is taken.
3. Mask every region that legitimately changes between runs: today's date, the clock, a loan balance that accrues daily, a random avatar. An unmasked moving value diffs on every run and teaches the team to ignore diffs.
4. Run the comparison in CI on every change touching the page, its styles, or its data: capture fresh screenshots at each viewport and diff against the baseline.
5. Read every diff region by region. Classify each one: intended (the change the work ordered), accidental (a side effect), or noise (anti-aliasing, a font render difference between machines).
6. Fix the accidental diffs in the code. For intended diffs, record the reason and update the baseline — one baseline update per named change, never a blanket refresh.
7. Keep noise below the threshold: pin the font, run captures on the same machine image in CI, and set the threshold in the plan, not in a comment. If noise keeps tripping the gate, fix the capture environment before raising the threshold.
8. Store the failing diff images with the CI run: the baseline, the new capture, and the highlighted diff, so the reviewer sees what changed without re-running anything.

## Outputs

- The visual-regression plan, filled in for the pages under test.
- Baseline screenshots per page and viewport, versioned with the code.
- A diff report per run: changed regions, classification, and the decision for each.
- Baseline updates, each with a named reason and an approver.
- The failing diff images attached to the CI run that produced them.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The page looks fine on my screen, no screenshot needed | Your screen is one viewport, one font, one data set — the break lives on the viewport or the data you did not check |
| Every diff is just noise, update the baseline | A baseline updated without reading the diff hides the real break inside the noise, and the next diff is trusted even less |
| Masking the changing parts hides real bugs | Masking hides only the values the plan names; an unmasked layout shift still diffs, and a masked region is reviewed, not forgotten |
| Visual tests are too slow for CI, run them by hand | A visual check run by hand runs never; a slow gate that runs beats a fast check that does not exist |

## Red flags

- A baseline was updated with no reason recorded, or to make CI green.
- Diffs are approved without opening the diff image.
- The threshold was raised to quiet a failing run instead of fixing the capture.
- A masked region covers a layout area, not just a changing value.
- Screenshots are taken before the page settles, so spinners and skeletons diff.
- Only one viewport is captured, and the break ships on mobile.

## Golden run

- **Input:** the loans list page for borrower Amina Rahman (b-1042), showing 3 loans — L-2041 active at BDT 250,000, L-1987 overdue at BDT 80,000, L-1902 fully repaid at BDT 120,000 — captured at 1440px and 390px, threshold 0.1%, the disbursement date masked.
- **Expected output:** baseline screenshots for both viewports, a diff report with zero unclassified regions, and one intended diff — the new overdue badge on L-1987 — approved with its reason, baseline updated for that region only.
- **Pass criteria:** every diff region is classified, the accidental shift of the filter bar at 390px is fixed rather than baselined, and the run passes with the threshold unchanged.
- **Cost:** medium — two viewports, seeded data, the real app running, local only.
- **Context:** ~1714 tokens to load the full skill; ~61 tokens descriptions-first.

## Done means

- [ ] The visual-regression plan is filled in: pages, viewports, threshold, masks.
- [ ] Baselines exist per page and viewport, versioned with the code.
- [ ] Every masked region is a changing value, never a layout area.
- [ ] Screenshots are taken after the page settles, never mid-loading.
- [ ] Every diff region is classified: intended, accidental, or noise.
- [ ] Accidental diffs were fixed in code, not baselined away.
- [ ] Each baseline update has a named reason and an approver.
- [ ] Failing diff images are attached to the CI run.
