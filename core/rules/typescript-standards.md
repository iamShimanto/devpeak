# TypeScript standards

These rules apply to every TypeScript file in the project. They sit under the coding standards — nothing here overrides them — and they add the TypeScript-specific shape of writing code that stays correct when it is read again in six months.

## Strict mode is on, everywhere

- The project runs TypeScript in strict mode, and no file opts out of it.
- Why: strict mode catches the null that would have crashed at runtime and the implicit any that would have hidden a wrong type. Opting out of it in one file is opting out of the safety net exactly where the code is hardest to reason about.
- If strict mode flags a piece of code, fix the code. Do not silence it with a comment unless the reason is written down next to the suppression, and a suppression without a reason is a defect.

## Erasable TypeScript only under type stripping

- Where the project runs `.ts` files directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces, and no other syntax that needs a type-aware transform to disappear.
- Why: type stripping removes types and nothing else. A feature that survives only because a bundler rewrote it will fail the moment the file runs under the plain runtime, and the failure will look like a syntax error in code that compiled clean.
- If a file needs an enum, use a plain object with `as const` and a union of its values. If it needs a namespace, use a module.

## No any without a written reason

- Do not use `any`. Where a value genuinely cannot be typed — a boundary with an untyped library, a dynamic payload — use `unknown` and narrow it, or write the reason for the `any` in a comment next to it.
- Why: `any` turns the type checker off for that value and everything it touches. One `any` at a boundary spreads silently through every function that receives the value, and the checker stays quiet the whole way.
- A review that finds an `any` with no reason next to it sends the change back.

## Types at module boundaries

- Every exported function, every public method, and every value that crosses a module boundary carries explicit types: parameter types, return types, and the shape of any object it accepts or returns.
- Why: the boundary is where two authors meet. A typed boundary is a contract a reader can trust without opening the implementation; an untyped one is a guess that drifts every time the implementation changes.
- Inside a function body, let the checker infer. Annotate where inference would guess wrong or where a reader needs the shape spelled out.

## Framework built-ins first

- Use the framework's built-ins before reaching for a hand-rolled version: the image component for images, the link component for navigation, the Metadata API for page metadata, Server Components first, and the framework's own data-fetching and caching where it offers one.
- Why: the built-ins are tested, maintained, and understood by the next person who reads the code. A hand-rolled replacement is a maintenance burden the project carries for as long as it lives, and it is usually slower.
- If a built-in genuinely does not fit, write down why before building the replacement, so the next reader can tell whether the reason still holds.

## Narrow types, small unions

- Prefer narrow types over broad ones: literal unions for a fixed set of values, discriminated unions for shapes that differ by a tag, and branded types where two strings must never be mixed up.
- Why: a narrow type makes the wrong value a compile error instead of a runtime surprise. A string that can be anything will, eventually, be the wrong thing.
- Do not widen a type to make a call site compile. If the call site cannot produce the narrow type, the call site is wrong, not the type.

## No unused parameters or imports

- A function takes only the parameters it uses, and a file imports only what it uses. The linter flags both, and the flag is fixed, not ignored.
- Why: an unused parameter is a lie about what the function needs, and an unused import is a lie about what the file depends on. Both make the next reader work harder for no reason.
- If a parameter exists only because an interface demands it, prefix it with an underscore and say why in a comment.
