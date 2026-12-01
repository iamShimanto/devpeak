<!--
When to use: when one user journey needs end-to-end tests — the steps, the seed data, and the stable selectors.
When not to use: do not use it for logic that belongs in a unit test, and never write an end-to-end test with a flaky wait or a timing guess.
-->

# End-to-end test plan: <Journey name>

This plan covers the end-to-end tests for <journey, e.g. "sign up and create the first project"> — the steps, the seed data, and the selectors that must not break.

## Journey

- Journey: <the user goal, in one sentence>.
- Entry point: <e.g. the landing page> — exit point: <e.g. the project dashboard showing the new project>.
- The app under test: <how it is started, e.g. `npm run dev` against the test database, URL `<url>`>.
- Browser: <e.g. Chromium, desktop 1280×800 and mobile 390×844>.

## Seed data

- Before the suite: <e.g. a clean database, one demo user with known credentials>.
- Before each test: <e.g. the database is reset; the user starts signed out>.
- Seed data is created through: <the API / the seed script — never by clicking through the UI>.

## Steps

| # | Step | Selector | Expectation |
| - | ---- | -------- | ----------- |
| 1 | <e.g. open the signup page> | `<selector, e.g. [data-testid="signup-link"]>` | <page loads, no console errors> |
| 2 | <e.g. fill the form> | `<selector>` | <fields accept the input> |
| 3 | <e.g. submit> | `<selector>` | <redirect to <page>> |
| 4 | <e.g. create the first project> | `<selector>` | <project appears on the dashboard> |

- Every step waits for: <the element or the network state — never a fixed sleep>.
- Selectors are `data-testid` attributes: <text and CSS classes change; test ids do not>.

## Cases

- Happy path: <the steps above, end to end>.
- Validation: <e.g. submitting an empty form shows the named errors and stays on the page>.
- Error: <e.g. the server fails once — the page shows the error state and the retry works>.
- Permissions: <e.g. a signed-out user is redirected to login at step <n>>.

## Stable selectors

- New selectors added for this journey: <list them with the element each one targets>.
- A selector change is a test change: <if the UI renames a test id, the test is updated in the same change>.

## Flakiness rules

- No `sleep`, no fixed waits — wait for a state, not a time.
- A test that fails twice in a row for a timing reason is quarantined — see the flaky test report.
- The suite runs: <e.g. on every PR, and nightly against staging>.

## Pass bar

- All cases green on CI, three runs in a row, with zero retries.
- Runtime target: <e.g. under 5 minutes>.
- Owner: <name>, review date: <date>.
