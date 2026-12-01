---
name: react-patterns
description: Build one React feature the standard way — components, hooks, state, and data fetching — with a test; use it when the spec calls for a feature in React.
invoked-by: model
cost: medium
---

## Purpose

A React feature is a set of small components, a state shape, and a data flow — and if any of those is missing, the feature is half built. This skill builds exactly one feature per run: its components, its hooks, its state, and its data fetching, with a test that proves it behaves. If the spec lists three features, run it three times.

Where this skill overlaps with build-component, it does not repeat it: build-component owns one reusable component, and this skill owns the feature around it — the component split, the hooks, the state, and the data. One run may call on both, but each owns its own part.

## Inputs

- The approved spec section for this feature: what it shows, what the user can do, and what data it needs.
- The data the feature needs, and which module or service provides it.
- The project's existing components and conventions, so the new feature fits the structure instead of inventing its own.
- The state decision for the feature, if the lead has already made it.

## Steps

1. Read the spec section for the feature. Note what it shows, what the user can do, what data it needs, and what happens when the data fails to load. If the purpose or the data source is unclear, stop and raise it — do not invent a feature shape.
2. Decide the component split: which parts are separate components, what props pass between them, and what each component owns. Put shared UI in a shared component, not copied into every screen.
3. Decide the state shape, in writing, before building: what is local, what is shared, what is fetched from the server — and why. Record the decision so a later reader can tell whether shared state is shared by design or by accident.
4. Build the components with the build-component skill: props, states, tests, and a usage note. This skill does not repeat that work — it checks that the components fit the split and the state decided above.
5. Write the hooks the feature needs: one hook does one job, effects exist only where a side effect genuinely lives, and data fetching belongs in the data layer, not in an effect that runs on every render.
6. Fetch the data through the service layer, with loading and error states the user can see. A feature without a loading state shows a blank screen exactly when the user most needs information.
7. Set up the shared state, if the feature genuinely needs it, in the smallest store that holds it — and no bigger. Shared state is a cost, not a default.
8. Write the test for the feature, as the react-vue-testing-specialist defines 'tested': the success case, the empty case, the loading and error states seen working, and the state transitions. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step — a `.js` extension in the import does not reliably resolve to the `.ts` file under type stripping.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the feature to code-review with the spec section, the state decision, and the test results attached. Do not merge, and do not start the next feature, until the review verdict is in.

## Outputs

- One complete feature: its components, hooks, state, and data fetching.
- A written state decision for the feature, with the reason.
- A test covering the feature's states and interactions, handed to code-review with the test results attached.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The state can be decided while building | The next person cannot tell whether shared state is shared by design or by accident, and changes it wrong |
| Effects can fetch the data, it is simpler | Data fetching belongs in the data layer; an effect that fetches on every render is a waterfall the user pays for |
| Memoising everything makes it fast | Memoisation needs a measurement, not a feeling — wrapping everything hides the slow part instead of fixing it |
| The loading state can be added later | Later rarely comes, and a feature without one shows a blank screen when the data is slow or fails |

## Red flags

- A component has no loading or error state, or they were never seen working.
- Shared state holds values only one component uses.
- An effect fetches data, or runs on every render.
- Props are mutated by a child component.
- Everything is wrapped in a memo with no measurement behind it.
- Independent data is fetched one after another instead of in parallel.

## Golden run

- **Brief/input:** the spec asks for a feature that lists items, filters them by a search box, and shows an empty state when nothing matches — with the list data fetched from the service layer.
- **Expected output shape:** small components with plain props, one hook for the filter, a written state decision (filter local, list fetched), loading and empty states seen working, and a test covering success, empty, loading, and error.
- **Pass criteria:** the feature renders, loading and empty states have been seen working, the state decision is written down with its reason, and all tests, lint, and type checks pass.
- **Cost:** medium — one focused run, local only, no external calls.
- **Context:** ~1581 tokens to load the full skill; ~38 tokens descriptions-first.

## Done means

- [ ] The feature matches the spec: the right screens, the right data, the right actions.
- [ ] The component split and the state decision are written down with the reason.
- [ ] Data is fetched through the service layer, with loading and error states seen working.
- [ ] Components take plain props in and emit plain events out; shared state holds only what is genuinely shared.
- [ ] The feature's test covers the success, empty, loading, and error states, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The feature has been handed to code-review and not merged before its verdict.
