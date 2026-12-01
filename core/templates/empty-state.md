<!--
When to use: when a list, search, or collection can legitimately have nothing in it yet — first use, no matches, all items done — and the blank page must guide the user forward.
When not to use: for a loading state (use the loading-state template); for an error (use the error-boundary template); for a page that always has content (no empty state exists).
-->

# Empty state spec: <Surface name>

One empty state for <the surface, e.g. the projects list when the user has no projects yet>. An empty state is not a dead end — it explains why it's empty and offers the next step.

## When it appears

- Condition: `<exactly when — e.g. the user has created no <records> yet>`
- Distinct from: `<no-results-after-search (different message, different action) | all-items-done (different message, no action) — list the sibling states>`
- Never shows: `<while loading — the loading state owns that moment>`

## Message

- Heading: `<exact text, e.g. "No <records> yet">`
- Body: `<one sentence explaining why, e.g. "<Records> you create will appear here.">`
- Tone: `<plain and helpful — never blaming the user for the emptiness>`
- No-results variant: `<heading "No <records> match <query>." plus a Clear filters action — if search applies here>`

## Illustration

- Illustration: `<none | a simple line illustration | an icon — pick one; it must match the product's illustration style>`
- Size: `<e.g. 120px, centred above the heading>`
- Decorative: `<the illustration is aria-hidden; it carries no information the text doesn't>`
- Rule: `<one illustration per empty state; never a stock photo that implies content exists>`

## The action that fills it

- Primary action: `<label, e.g. "Create your first <record>" — the action that makes this state go away>`
- Action destination: `<where it goes — e.g. opens the create form>`
- Secondary action: `<none | e.g. "Import <records>" or "See an example" — at most one>`
- No action: `<if there is genuinely nothing the user can do, say so — "Your <records> will appear here when <event happens>." — and do not fake a button>`

## Layout

- Placement: `<centred in the content area, vertically centred where the list would be>`
- Width: `<max <e.g. 480px> of text; the heading and body never stretch full-width>`
- Surroundings: `<the page header and filters stay visible; only the list area is replaced>`

## Accessibility

- Heading level: `<the heading is at the right level for the page>`
- Focus: `<if the empty state appears after an action, focus moves to its heading>`
- Contrast: `<body text meets 4.5:1; the illustration needs no contrast — it is decorative>`

## Done means

- [ ] The exact condition for showing it is written down.
- [ ] Heading, body, and the filling action are written out.
- [ ] It is distinct from loading, error, and no-results states.
- [ ] The user always has a next step — or an honest statement that there is none.
