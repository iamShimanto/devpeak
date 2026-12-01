---
name: pattern-scan
description: Find the idiomatic pattern for one problem in the ecosystem — from the official docs and examples — before inventing a shape of your own; use it when a feature needs a pattern the studio has not used before.
invoked-by: model
cost: low
---

## Purpose

Every ecosystem already solved the common problems, and its idiomatic
pattern is written down in its official docs: how to fetch data, how
to handle errors, how to structure a feature. A shape invented from
scratch will disagree with that pattern in small ways, and every
disagreement is a surprise for the next reader. This skill finds the
idiomatic pattern first, cites it, and hands it to the build — so the
studio writes code the ecosystem recognises.

A pattern-scan is not a copy instruction. The pattern is the shape;
the feature's own logic still has to be written. Where the pattern
does not fit the feature, the skill says so and names the difference,
instead of forcing the feature into a shape that does not hold it.

## Inputs

- One problem and the feature it belongs to.
- The official docs and examples for the stack in use.
- The spec section the pattern will serve.

## Steps

1. Write the problem down in one sentence: what must happen, not
   how. A problem written as a solution ("use a hook") has already
   decided the pattern before looking.
2. Find the idiomatic pattern in the official docs: the docs page
   that shows how this problem is solved in this stack, with its
   URL. A pattern from a blog post is a candidate, not the idiom —
   the official docs are the source.
3. Record the pattern: the shape, the names it uses, and the rules
   it follows (where state lives, where errors are handled, what
   must not be done). Each rule with its docs URL.
4. Check the fit: does the pattern hold this feature's case, or
   does the feature need something the pattern does not cover? Name
   the difference either way.
5. Where the official docs show an example, vet it with
   example-scan: does it run against the cited version, and does it
   prove what it claims?
6. Hand the pattern to the spec-writer with its citations. The spec
   names the pattern; the build follows it.

## Outputs

- The pattern: shape, names, and rules, each with its docs URL.
- The fit verdict: the pattern holds this feature, or the named
  difference where it does not.
- The vetted example, where one exists.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I know the pattern, I have written it before." | The pattern as you remember it may be last year's pattern. The docs are the check. |
| "Our case is special, the idiom will not fit." | A special case is decided after reading the idiom, not before. The difference is named, not assumed. |
| "Any shape works as long as the tests pass." | Tests pass on any shape. The next reader pays for a shape nobody recognises. |
| "The docs do not show this pattern." | Then the pattern is not the idiom — it is a choice, and the spec records it as a choice with its reason. |

## Red flags

- A pattern taken from a blog post and presented as the idiom.
- A pattern applied without checking whether it fits the feature.
- A difference from the idiom left unnamed.
- An example used without vetting it against the cited version.
- A shape invented with no docs behind it.

## Golden run

- **Input:** the loans feature needs the idiomatic pattern for
  server state in React: fetching, caching, and invalidation.
- **Expected output:** the pattern named from the official docs
  (server state cached by key, mutations invalidate the key), with
  the docs URLs for each rule; the fit verdict (the pattern holds,
  with one named difference: the loans list must refetch on return,
  which the pattern covers through invalidation); the official
  example vetted by example-scan.
- **Pass criteria:** pattern from the official docs with URLs, fit
  verdict with the difference named, example vetted, spec names the
  pattern.
- **Cost:** low — one docs read, one fit check.
- **Context:** ~1099 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] The problem is written as what must happen, not how.
- [ ] The pattern is from the official docs, with URLs.
- [ ] The fit verdict is stated, with differences named.
- [ ] The example is vetted against the cited version.
- [ ] The spec names the pattern it follows.
