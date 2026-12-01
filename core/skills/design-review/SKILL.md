---
name: design-review
description: Review one design before it is built — completeness, states, flows, and component coverage — so the build starts from a design with no gaps; use it when a design is ready and before any code is written from it.
invoked-by: both
cost: medium
---

## Purpose

A design with a gap is a build with a guess: the missing empty state, the flow with no way back, the date shown two ways on two screens, the button drawn by hand on every screen because no component exists for it. Design-review reads one design before it is built — every screen, every state, every flow, every component — and lists what is missing, inconsistent, or unbuildable, while it is still cheap to fix.

The review starts from the build, not the beauty. Ask what a developer needs to build this design without guessing: every screen, every state, every word, every component, every flow. A design that looks complete and leaves the empty state to imagination is incomplete — the review finds the gap before the build fills it with a guess.

The neighbours draw the boundary of this skill. design-to-code translates an approved design into working code — design-review judges the design before it is approved for translation. prototype-review reviews a prototype against the question it must answer — design-review reviews the design itself, before any prototype is built from it. doc-review reviews a document for accuracy — design-review reviews a design for buildability, and hands wording questions there.

## Inputs

- The design: every screen, at the widths the spec names, with its states.
- The spec section the design serves, so each screen maps to a promised behaviour.
- The component library, so the review can say what exists and what is missing.
- The flows: how a user moves between screens, and where each flow ends.

## Steps

1. List every screen in the design and the behaviour it serves. A screen with no behaviour, or a behaviour with no screen, is a finding before any judgement is made.
2. Walk every state on every screen: loading, empty, error, one row, many rows, long text. A state with no design — a blank page, a spinner with no end — is blocking.
3. Walk every flow end to end: from entry to exit, and back. A flow with no way back, a dead end, or a step that skips a required confirmation is a finding.
4. Check consistency across screens: the same concept has the same wording, the same date format, the same spacing, the same component. A date shown as DD/MM on one screen and MM/DD on another is a finding — the build will copy one of them.
5. Check component coverage: every repeated element maps to a component in the library. An element drawn by hand on three screens with no component is a finding — the build will draw it three different ways.
6. Check buildability: every interaction in the design can be built with the stack — no hover-only action on a mobile screen, no animation the budget cannot afford, no data the API does not return. An unbuildable interaction is a finding, not a challenge.
7. Sort findings by severity — blocking (a missing state, a dead-end flow, an unbuildable interaction), major (inconsistent wording or format, a missing component), minor (one spacing token, wording) — and give the verdict: APPROVED when there are no blocking findings, NEEDS CHANGES otherwise.
8. Hand the findings to the designer with concrete fixes, each tied to a screen and an element — "add the empty state for a borrower with no statements, with the Create statement button" is a fix; "tighten the design" is not.

## Outputs

- Findings grouped by severity: blocking, major, minor, each tied to a screen and an element.
- The state walk: which states were checked on each screen, and what each showed.
- The component gap list: elements with no component, and which component each needs.
- A verdict: APPROVED or NEEDS CHANGES, with the reason in one sentence.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The empty state is obvious, the developer will handle it | A developer handling a missing state is a developer guessing — the guess ships, and the guess is usually a blank page |
| The design is approved, reviewing it now is late | Reviewing before the build is the cheapest moment — after the build, every fix is a rebuild |
| Consistency is the developer's job | Consistency across screens is decided in the design — the developer copies what the design shows, including its contradictions |
| The component can be built when needed | A component built three times, once per screen, is three components — the library decides before the build |

## Red flags

- A screen with no empty, loading, or error state designed.
- A flow with no way back, or a dead end.
- The same concept worded or formatted differently on two screens.
- A repeated element with no component in the library.
- An interaction the stack cannot build, or the API cannot feed.
- A verdict of APPROVED with a blocking finding still open.

## Golden run

- **Input:** the design for monthly statements has 6 screens. The review finds: no empty state for a borrower with no statements, and no error state for a failed PDF download; no way back from the statement detail to the list; dates shown as DD/MM on one screen and MM/DD on another; the download button drawn by hand on every screen with no component.
- **Expected output:** a review with 2 blocking findings (the missing empty state; the missing error state for a failed PDF), 1 major (no way back from the detail to the list), 1 major (the inconsistent date formats), 1 minor (the download button with no component), a NEEDS CHANGES verdict, and a concrete fix per finding.
- **Pass criteria:** every screen was listed against its behaviour, every state was walked, every flow was walked end to end, consistency was checked across screens, component coverage was checked, every finding names its screen and element, and the verdict matches the findings.
- **Cost:** medium — one design read plus a state and flow walk.
- **Context:** ~1671 tokens to load the full skill; ~52 tokens descriptions-first.

## Done means

- [ ] Every screen maps to a promised behaviour, and every behaviour has a screen.
- [ ] Every state was walked on every screen: loading, empty, error, one row, many rows.
- [ ] Every flow was walked end to end, with a way back.
- [ ] The same concept has the same wording and format on every screen.
- [ ] Every repeated element maps to a component in the library.
- [ ] Every interaction can be built with the stack and fed by the API.
- [ ] Findings are grouped by severity, each with a concrete fix.
- [ ] The verdict is APPROVED only with zero blocking findings.
