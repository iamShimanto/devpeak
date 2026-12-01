<!--
When to use: when a part of the app can throw during render and must fail gracefully — a widget, a panel, a page section — with a fallback the user can act on.
When not to use: for a failed network request (show the inline error/retry state instead); for a whole-app crash on load (that needs the app-level error page); for expected empty or loading states.
-->

# Error boundary spec: <Boundary name>

One error boundary around <the surface it protects, e.g. the dashboard widgets panel>. It catches render failures in its subtree and shows a fallback instead of a blank page — the rest of the app keeps working.

## What it catches

- Catches: `<render errors in child components — a failed widget, a bad prop, a null dereference during render>`
- Does not catch: `<event-handler errors, async errors, server errors, errors in the boundary itself — each has its own handling>`
- Scope: `<one boundary per <e.g. widget panel> — never one giant boundary around the whole app, and never a boundary per tiny element>`

## Fallback UI

- Heading: `<exact text, e.g. "Something went wrong with this section.">`
- Body: `<one sentence, e.g. "The rest of the page still works — try loading this section again.">`
- Retry action: `<label, e.g. "Try again" — resets the boundary and re-renders the children>`
- Secondary action: `<none | e.g. "Go to the home page" — only if retry cannot plausibly fix it>`
- Appearance: `<a bordered panel in place of the failed section — same size as the section, never a full-page takeover>`
- No technical detail: `<the user never sees a stack trace, an error code, or a component name>`

## Error reporting

- What is reported: `<the error message, the component stack, the route, and the time — never user data from props or state>`
- Where it goes: `<the project's error service, e.g. <service name> — or the structured log, with a correlation id>`
- When: `<on every catch, once per failure — a retry that fails again reports again, not silently>`
- User-visible id: `<the fallback shows a short reference, e.g. "Error ref: <id>" — so support can find the report>`

## Recovery

- Retry: `<resets the boundary state and re-renders; a second failure shows the same fallback>`
- Retry limit: `<after <e.g. 3> failed retries the retry button is replaced with "Reload the page">`
- State: `<the rest of the app keeps its state; only the failed subtree is reset>`

## Accessibility

- Announcement: `<the fallback heading is announced via role="alert" when it appears>`
- Focus: `<focus moves to the fallback heading so keyboard users land on it>`
- Contrast: `<fallback text meets 4.5:1>`

## Done means

- [ ] The protected surface and the caught error types are written down.
- [ ] Fallback copy and both actions are written out.
- [ ] Reporting sends the stack without any user data.
- [ ] A forced render error proves the fallback appears and retry works.
