---
name: clickable-prototype
description: Build an interactive prototype with fake navigation and stub data that a stranger can click through end to end, with no backend; use it when a flow must be proved with real clicks before it is built.
invoked-by: both
cost: medium
---

## Purpose

A flow described in words is a flow nobody has tried. This skill
builds a clickable prototype: screens a stranger can actually click
through, from the first screen to the last, with fake navigation
and stub data standing in for the real thing — and no backend at
all. If a stranger can reach the end without help, the flow works.
If they cannot, the flow is wrong, and it is cheap to learn that
now.

A clickable prototype is not a wireframe. A wireframe is static,
low-fidelity layout: boxes on a page, no interaction. A clickable
prototype is interactive: buttons that lead somewhere, forms that
accept input, data that looks real. It is also not a working
prototype: a working build proves the technology — the data, the
logic, the integration. A clickable prototype proves the flow, not
the tech.

## Inputs

- The wireframe from wireframe: the screens and the flow to make clickable.
- The flow's end state: what the user has done when they finish.
- Stub data: a small set of realistic-looking records to stand in for real data.

## Steps

1. Take the wireframe and build each screen as a real page the
   user can see and click. Keep the layout the wireframe agreed;
   do not redesign while building.
2. Wire the navigation: every button and link leads to the screen
   the flow says it leads to. A button that goes nowhere is a
   lie in the prototype — remove it or wire it.
3. Fill the screens with stub data that looks real: named loans,
   plausible rates, complete rows. Stub data that looks fake
   teaches nothing, because the tester stops believing the flow.
4. Make the forms accept input and show what would happen next,
   without saving anything. A submit that does nothing teaches
   the tester that the product does nothing.
5. Hand it to a stranger and watch, without helping. Note where
   they pause, where they go back, and where they give up. Fix
   the flow at the first place they stall, then test again.

## Outputs

- The clickable prototype: every screen linked, every step reachable, no backend.
- The stranger test notes: where they paused, went back, or gave up.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The team already walked the flow." | The team knows where everything is. A stranger does not, and the stranger is the user. Only a stranger's clicks prove the flow. |
| "Stub data is good enough as lorem ipsum." | Filler text tells the tester the screen is not real, so they stop behaving like a user. Stub data must look real to be tested. |
| "We will wire the dead buttons later." | A dead button in a prototype is a step the flow claims exists but does not. The test then measures the prototype's gaps, not the flow. |
| "No backend means it is not worth testing." | The backend is not what is being tested. The flow is. A flow that fails with fake data will fail with real data too. |

## Red flags

- A button or link that goes nowhere.
- Stub data that is obviously fake or incomplete.
- A form that accepts input and shows nothing in return.
- A stranger test run by someone who explains the flow as they go.
- A prototype that needs a backend to be clicked through.

## Golden run

- **Input:** the loans flow from wireframe: landing page, loans
  list, loan detail, and the apply form, with stub data for five
  loans.
- **Expected output:** a stranger clicks landing page to loans
  list, opens one loan, compares two loans, and submits the apply
  form, reaching a confirmation screen — with no backend and no
  help.
- **Pass criteria:** every button leads somewhere; stub data looks
  real; the stranger reaches the confirmation screen unaided in
  under five minutes.
- **Cost:** medium — four screens, one stranger test.
- **Context:** ~1097 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every screen from the wireframe is built and clickable.
- [ ] Every button and link leads to the screen the flow promises.
- [ ] Stub data looks real and complete.
- [ ] Forms accept input and show the next step.
- [ ] A stranger reached the end state unaided.
- [ ] No backend was built or needed.
