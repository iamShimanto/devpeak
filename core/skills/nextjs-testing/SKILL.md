---
name: nextjs-testing
description: Add tests for one Next.js page or route handler — what to test, test setup, mocking data fetching instead of the framework, loading, error, and empty states, and accessibility assertions; use it when a page or route handler needs tests.
invoked-by: model
cost: medium
---

## Purpose

A Next.js page or route handler is tested where it breaks, and it breaks in its states: the data is slow, the data is empty, the data fails, the form field is wrong, the button cannot be reached by keyboard. This skill adds tests for exactly one page or one route handler per run — if the spec lists three pages, run it three times. The tests render the page or call the handler the way the real app does, and they assert the states the spec promises, including the accessibility of the page.

The tests do not test the framework. They test what the project built on top of it: the page's behaviour, the handler's contract, and the states the user actually meets. A test that only proves the happy path, on fast data, with a mouse, is not a test of the page.

## Inputs

- The page or route handler under test, and the spec section behind it.
- The states the page or handler must survive: loading, loaded, empty, error, and every error case in the contract for a route handler.
- The service layer the page or handler reads from, so data fetching can be mocked at the right boundary.
- The project's test setup, conventions, and agreed error shape.
- The accessibility bar the project has agreed — labels, roles, alternative text, and keyboard use.

## Steps

1. Read the spec section and the code under test. List every state the page or handler must show: success, empty, loading, error — and for a route handler, every error case in its contract. If a state in the spec has no way to be triggered in a test, stop and raise it — do not quietly skip it.
2. Set up the test the way the real app runs it: render the page with its layout and providers, or call the route handler with a real-shaped request. Do not strip the page down to a bare component to make the test easier — the stripped test proves the stripped page.
3. Mock data fetching at the service boundary: the service returns the fixture data, the test asserts what the page does with it. Mock the data, not the framework — never mock the routing, the rendering, or the caching to make a test pass. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
4. Write the success test first: the page shows the right data, the handler returns the contract's response shape and status code.
5. Write the empty test: the page shows its empty state when there is nothing to list, the handler returns the empty result the contract promises — not a crash, not a blank screen.
6. Write the loading and error tests: the loading state appears while the data is pending, and the error state appears when the fetch fails. Both must be seen, not just written — a test that never triggers the state proves nothing.
7. Write the route-handler error tests, one per error case in the contract: invalid input, missing resource, unauthorised access — each returning the project's agreed error shape with the right status code.
8. Add the accessibility assertions to the page tests: every form field has a label, every image has meaningful alternative text, every control is reachable and usable by keyboard. A page that fails these is not done, even if every other test passes.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test. A test weakened to pass is a lie the next person will believe.
10. Hand the tests to code-review with the code they cover, all tests passing, and a note on what is tested, what is mocked and why, and what is deliberately not tested.

## Outputs

- Tests for one page or one route handler covering the success, empty, loading, and error states, and every error case in the contract.
- Accessibility assertions inside the page tests.
- A note on what is mocked and why, and what is deliberately not tested.
- Passing tests, lint, and type checks, handed to code-review with the code they cover.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The happy path is enough, the states are edge cases | The states are what users actually hit — slow data, empty lists, failed fetches — and they are where the page breaks |
| Mocking the framework is fine, the test still passes | A test that stubs the framework tests the stub; it says nothing about the real page |
| Accessibility can be checked by eye later | By eye means never, and a missing label or unreachable control is a bug the tests were there to catch |
| The error state cannot be triggered in a test, skip it | An untestable state is a design problem — raise it, do not quietly skip the test |

## Red flags

- Only the happy path is tested, on fast data, with no empty, loading, or error case.
- The framework's routing, rendering, or caching is mocked to make a test pass.
- The database is mocked into a test that claims to cover the data path.
- A form field has no label in the test, or an image has no alternative text asserted.
- A test was weakened — an assertion removed, a mock made generous — to make it pass.
- An error case in the contract has no test.

## Golden run

- **Brief/input:** the spec asks for tests for the "loans list" page and its route handler — the page shows active loans with overdue highlighted and a filter by borrower; the handler returns the list with a total count and a 400 in the project's error shape for an invalid filter.
- **Expected output shape:** a page test covering the loaded list, the empty state, the loading state, and the error state, with accessibility assertions for the filter field's label and the list's structure; a handler test covering a successful list, an empty result, and an invalid filter returning the agreed error shape with a 400.
- **Pass criteria:** every state is seen in a passing test, the error case returns the contract's shape and status code, the accessibility assertions pass, and lint and type checks pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1865 tokens to load the full skill; ~59 tokens descriptions-first.

## Done means

- [ ] The success case is tested: the page shows the right data, the handler returns the contract's shape and status code.
- [ ] The empty case is tested: the empty state shows, not a crash or a blank screen.
- [ ] The loading state is tested and has been seen appearing while data is pending.
- [ ] The error state is tested and has been seen appearing when the fetch fails.
- [ ] Every error case in the route handler's contract has a test, returning the agreed error shape.
- [ ] Accessibility is asserted in the page tests: labels, alternative text, and keyboard-reachable controls.
- [ ] Data fetching is mocked at the service boundary; the framework is not mocked.
- [ ] No test was weakened to make it pass; untestable states were raised, not skipped.
- [ ] Lint and type checks pass on the new files.
- [ ] The tests have been handed to code-review with the code they cover.
