# Prototype code

Prototypes exist to answer a question fast: does this idea work at all? They are a tool for learning, not a shortcut to production.

## Labelled and isolated

- Every prototype is labelled as a prototype, in its own folder, clearly marked, and kept apart from production code. The label is part of the prototype, not an afterthought.
- Why: an unlabelled shortcut looks like finished work. The next person will build on it, and the shortcut becomes permanent by accident.
- Production code never imports prototype code. No real feature, route, or service may depend on a prototype folder.
- Why: the moment real code depends on a prototype, the prototype's shortcuts — no tests, no error handling, no security checks — become the system's behaviour.

## Converting a prototype

- Turning a prototype into real code means rewriting it to the full standards: tests, validation, error handling, security checks, and review. There is no "promote as-is" route.
- Why: a prototype was written to be thrown away. Keeping its structure and adding tests on top leaves the weak decisions underneath, where they are hardest to find.
- Delete the prototype when its question is answered. If it is not converted, it does not stay around "just in case".
- Why: a dead prototype left in the repo gets copied by someone in a hurry, and its shortcuts spread to a second feature.
- A prototype may use rough data, fake services, and hardcoded values — but never real user data and never real credentials.
