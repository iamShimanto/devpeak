<!--
When to use: when a page or component fetches data and must say what shows while it loads — skeleton or spinner — and what happens when loading takes too long.
When not to use: for an instant action under ~200ms (no loading state at all); for a full-page error (use the error-boundary template); for an empty result (use the empty-state template).
-->

# Loading state spec: <Surface name>

One loading state for <the surface, e.g. the dashboard's main panel>. Loading is a promise the content is coming — the layout must not jump when it arrives.

## Choice: skeleton vs spinner

- Pattern: `<skeleton | spinner | progress bar — pick one per surface and say why>`
- Skeleton: `<used when the layout is known — grey blocks matching the real content's shape>`
- Spinner: `<used when the layout is unknown or the wait is short — centred, with a label>`
- Progress bar: `<used only for a measurable upload or download with a real percentage>`
- Rule: `<never mix skeleton and spinner on the same surface>`

## What shows while loading

- Skeleton blocks: `<one block per content element, in the real order and sizes>`
- Text: `<label under the spinner, e.g. "Loading <records>…" — never a bare spinner with no words>`
- Layout stability: `<the loading state reserves the same height as the loaded content; nothing shifts>`
- Interaction: `<controls that need the data are disabled while loading; controls that don't need it stay usable>`
- Stale content: `<show the previous content dimmed with a spinner | replace it with a skeleton — pick one>`

## Timing

- Delay: `<show the loading state only after <e.g. 200ms> — faster loads show nothing>`
- Minimum display: `<once shown, keep it at least <e.g. 300ms> to avoid flicker>`
- Timeout: `<after <e.g. 15s> without a response, show the timeout state below>`
- Retry: `<the timeout state offers a Retry button that re-runs the same fetch>`

## Timeout and failure

- Timeout message: `<exact text, e.g. "This is taking longer than usual.">`
- Failure message: `<exact text, e.g. "Could not load <records>.">`
- Fallback: `<Retry button | a cached copy with a "last updated <time>" note — pick one>`
- Error reporting: `<the failed request is logged with its duration — see the error-boundary template for reporting>`

## Accessibility

- Announcement: `<aria-busy="true" on the loading region; screen readers hear the loading label>`
- Motion: `<the spinner animation stops when the user prefers reduced motion — show static text instead>`
- Focus: `<loading never moves focus; focus stays where the user put it>`

## Done means

- [ ] Skeleton or spinner is chosen, with the reason.
- [ ] Delay, minimum display, and timeout are numbers, not vibes.
- [ ] Layout does not shift between loading and loaded.
- [ ] Timeout state offers a way forward.
