---
name: event-handler
description: Handle one internal domain event — its trigger, its handler, and its failure — so one change causes the next step without coupling; use it when a change must cause another step inside the system.
invoked-by: model
cost: medium
---

## Purpose

When one change must cause the next step — a payment lands, so the loan balance updates; a loan is approved, so the funds are released — the first module should not have to know about the second. This skill adds exactly one internal domain event handler in one run — one event, one trigger that publishes it, one handler that reacts to it, and one failure rule for when the handler cannot finish. The publisher announces what happened, the handler does the next step, and neither one knows the other exists.

That inside-the-system scope is what makes this skill different from webhook-setup: an event-handler handles an internal event — a change inside this system causing another step inside this system — while webhook-setup delivers an event to an outside system, with a URL, a signature, and a receiver the team does not control. An internal handler never needs a public URL, and a webhook never runs the next step itself.

One handler reacts to one event in one run — one trigger, one handler, one failure rule. A handler that reacts to five events, or an event with five handlers hidden in one place, is the coupling the event was meant to remove, wearing an event's name.

## Inputs

- The approved spec, with the event, its trigger, and the step the handler must do.
- The project's event shape: the event name, its payload, and what the payload must carry.
- The publisher: the module and the change that publishes the event.
- The handler's target: the module, service, or record the handler changes.
- The project's event bus or dispatcher, and how handlers are registered with it.
- The project's logging and error conventions, so a failed handler is reported the same way everywhere.

## Steps

1. Read the spec for the event. Note what happened, what publishes it, and what the handler must do next. If any of those are missing, stop and raise it — do not invent an event the publisher never announced.
2. Define the event in one place: its name, its payload shape, and the version of that shape. The payload carries ids and the facts the handler needs, not whole records and not data the handler could fetch itself.
3. Publish the event at the trigger, once, in the module where the change happens. The publisher announces what happened and nothing more; it never calls the handler, never knows who listens, and never waits for the handler to finish.
4. Register one handler for the event, in the one place the project registers handlers. The handler does one step, and one step only, and returns when that step is done.
5. Make the handler idempotent: it must be safe to run twice for the same event, and the second run must change nothing. Give the handler a stable key from the event id, and check it before doing anything irreversible.
6. Decide the failure rule and write it down: what happens when the handler fails — retry, how many times, and where the event goes when it gives up — and what the publisher does, which is nothing, because the publisher already finished.
7. Keep the order honest: if the step must happen after the change is saved, publish only after the save succeeds; an event published before its change is saved announces something that never happened.
8. Write the tests: the handler runs when the event is published, does its one step, a second delivery of the same event changes nothing, and a handler that gives up is logged with its event id. If the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so the files resolve without a build step.
9. Run the tests, then the project's lint and type checks, on the new files. Fix failures in the code, not by weakening the test.
10. Hand the handler to code-review with the event shape, the failure rule, and the test results attached. Do not merge, and do not add the next handler, until the review verdict is in.

## Outputs

- One event: name, payload shape, and version, in one place.
- One publisher, announcing the event at the trigger and waiting for nobody.
- One handler, doing one step, registered in the one place handlers are registered.
- An idempotency rule, with a stable key from the event id and a double-delivery test.
- A written failure rule, including retries and where a given-up event goes.
- Passing tests for publish, handle, double delivery, and give-up logging.
- Passing lint and type checks on the new files.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The publisher can just call the handler, it is simpler | Simpler today, coupled tomorrow — every new listener means changing the publisher again |
| The payload can carry the whole record, the handler needs it | A stale record reacts to old data; an id lets the handler read the truth when it runs |
| This handler runs once per event, it does not need to be idempotent | Events are redelivered; "once" is a hope, and the second delivery must be safe |
| The event can be published before the change is saved, it is faster | Faster, and wrong — the handler then acts on a change that never happened |
| A failed handler can stay in the log, the team will check | Nobody checks a log file nobody reads; a failed handler with no watcher is a lost step |

## Red flags

- The publisher calls the handler directly, or waits for it to finish.
- The payload carries a whole record instead of ids and facts.
- One handler reacts to five events, or five handlers hide in one place.
- The event is published before the change that caused it is saved.
- A second delivery of the same event changes something twice.
- A handler that gives up leaves no trace where the team watches.
- The handler was added without a test for the double-delivery case.

## Golden run

- **Input:** the spec asks for a handler for a loans API with users, loans, and payments: when a payment is recorded, a PaymentRecorded event fires, and the handler updates that loan's outstanding balance once.
- **Expected output:** a PaymentRecorded event with its payload shape, a publisher in the payment recording step, one handler updating the loan balance, an idempotency key from the event id, a written failure rule, and tests covering publish, balance update, double delivery changing nothing, and give-up logging.
- **Pass criteria:** every test passes, lint and type checks pass, a payment updates the balance exactly once even when the event is delivered twice, and a handler that gives up is logged with its event id.
- **Cost:** one focused run, local only, no external calls.
- **Context:** ~1961 tokens to load the full skill; ~48 tokens descriptions-first.

## Done means

- [ ] The event is defined in one place, with its name, payload shape, and version.
- [ ] The publisher announces the event at the trigger and waits for nobody.
- [ ] One handler does one step, registered in the one place handlers are registered.
- [ ] The handler is idempotent, with a stable key from the event id and a double-delivery test.
- [ ] The failure rule is written down, including retries and where a given-up event goes.
- [ ] The event is published only after the change that caused it is saved.
- [ ] The publisher knows no handler; the handler knows no publisher.
- [ ] Tests cover publish, handle, double delivery, and give-up logging, and all tests pass.
- [ ] Lint and type checks pass on the new files.
- [ ] No test was weakened to make it pass; spec gaps were raised, not hidden.
- [ ] The handler has been handed to code-review and not merged before its verdict.
