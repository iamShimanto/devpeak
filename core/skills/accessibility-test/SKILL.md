---
name: accessibility-test
description: Run automated accessibility checks inside the test suite and CI — axe rules on every page, failing the build on violations; use it when a page must stay accessible on every change, not just on audit day.
invoked-by: both
cost: low
---

## Purpose

A page that passes an accessibility audit today can fail tomorrow: a new button without a name, a form field that lost its label, a colour change that drops contrast below the bar. Audits catch the page on the day they run; automated checks catch the change on the day it lands. This skill wires the checks into the test suite and CI, so every page the suite covers is checked on every change, and a new violation turns the build red before it reaches anyone.

The checks run against the rendered page, not the source: the same axe rules a browser extension runs, executed in the test — zero critical and serious violations allowed, every violation named with the element and the rule it breaks. The suite covers each page in its real states, not just its happy path: the empty list, the form with an error, the dialog open, the filter applied. A page that is accessible only when its list is full is not an accessible page.

The neighbours draw the boundary of this skill. a11y-check audits one finished page by hand and with tools — keyboard walked, screen reader listened to, contrast measured — and finds what automation cannot. accessibility-test automates what can be checked in the suite, so the audit's findings stay fixed and new violations are caught the same day they are written. mobile-accessibility makes native mobile screens usable — labels, contrast, enlarged text inside the app; accessibility-test covers the web suite, and a web check proves nothing about a native screen, or the other way round.

## Inputs

- The pages to cover, and the rendered page in the test — not source alone.
- The checker the project uses (axe-core, jest-axe, or the Playwright axe integration) and the rule set.
- The bar: zero critical and serious violations, and the WCAG level the project has set, usually AA.
- The plan in `core/templates/accessibility-test-plan.md`, listing each page and its states.
- The list of known violations, if any, each with an owner and an expiry date.

## Steps

1. Write the plan in `core/templates/accessibility-test-plan.md`: each page, each state to check — loaded, empty, error, dialog open, filter applied — and the bar for each. A page checked only in its happy path is checked in one state out of five.
2. Pick the checker and wire it into the suite: axe-core through jest-axe for component tests, or the Playwright axe integration for page tests. One checker, one rule set, everywhere — two checkers with two rule sets disagree about the same page.
3. Write one test per page per state: render the page, run the checker, assert zero critical and serious violations. The failure names the element and the rule, so the fix starts at the right line.
4. Cover the states that break accessibility most often: the form after a failed submit, the empty table, the dialog while open, the list after a filter. A violation that only appears in an error state is still a violation for the user who hits it.
5. Gate CI on the suite: a new critical or serious violation fails the build. No merging past a red accessibility check; a violation merged today is a barrier live tomorrow.
6. Keep a short known-violations list, if one is unavoidable: each entry names the element, the rule, the owner, and the date it must be fixed by. A violation with no owner and no date is a violation the team accepted silently.
7. Prove the suite can fail: remove a label from a form field and watch the test go red. A suite that stays green with a missing label checks nothing.
8. Re-check after every fix in the suite, and hand the remaining hand-checkable findings — keyboard path, screen-reader flow, focus order — to the manual audit, which automation cannot do.

## Outputs

- Automated accessibility tests for each covered page, in each of its states.
- A CI gate that fails the build on a new critical or serious violation.
- A known-violations list, each entry with an owner and an expiry date.
- A note on what automation cannot check, handed to the manual audit.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The page passed a manual audit last month | The audit checked last month's page; this month's button without a name was never audited, and only the suite catches it the day it lands |
| Automated checks only catch a third of issues | A third caught on every change is a third that never reaches a user — the rest is what the manual audit is for, not a reason to skip the third |
| The empty and error states are edge cases | A user who cannot read the error on a failed loan application is locked out of the exact moment they need the page most |
| Known violations can wait until the next audit | A violation with no owner and no date is a violation accepted silently; the list gives each one an owner and an expiry date |

## Red flags

- A page is checked only in its happy path, never empty, in error, or with a dialog open.
- The suite allows critical or serious violations to pass.
- Two checkers with different rule sets run on the same page.
- A known violation has no owner and no expiry date.
- The suite stays green when a label is removed from a form field.
- CI does not gate on the accessibility suite, so violations merge anyway.

## Golden run

- **Input:** the loans list page for borrower Amina Rahman (`b-1042`): a filter form, a table of her 27 loans totalling ৳1,840,000, an empty state, and an error state after a failed filter submit.
- **Expected output:** axe checks on the loaded, empty, error, and filtered states, each asserting zero critical and serious violations, with the filter input labelled, the table headers announced, and contrast at AA.
- **Pass criteria:** every state passes with zero critical or serious violations, removing the filter label turns the suite red, and CI gates the merge on the suite.
- **Cost:** low — one page, four states, one checker, local only, no external calls.
- **Context:** ~1696 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] The plan lists every page and every state: loaded, empty, error, dialog open.
- [ ] One checker and one rule set run everywhere in the suite.
- [ ] Each page and state asserts zero critical and serious violations.
- [ ] The failure names the element and the rule it breaks.
- [ ] CI fails the build on a new critical or serious violation.
- [ ] Every known violation has an owner and an expiry date.
- [ ] Removing a label turns the suite red.
- [ ] Hand-checkable findings are handed to the manual audit, not dropped.
