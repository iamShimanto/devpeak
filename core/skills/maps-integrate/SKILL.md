---
name: maps-integrate
description: Integrate one maps provider — geocoding, places, and map display — with keys kept secret and usage kept inside its limits; use it when a product needs places, addresses, or a map.
invoked-by: model
cost: medium
---

## Purpose

Maps look simple — a pin, an address, a search box — and the
failures are quiet: an address that geocodes to the wrong city, a
key that leaks into the client, a bill that grows because every
keystroke calls the API. This skill integrates the provider so
the map is right, the key is safe, and the usage stays inside its
limits.

It integrates one provider for one product, with the key on the
server and the calls debounced, cached, and counted.

## Inputs

- The provider: its geocoding, places, and map APIs, and its
  pricing.
- The uses: what the product needs — an address lookup, a place
  search, a map display.
- The key rules: where the key lives, and what it may call.

## Steps

1. Read the provider's official docs — version-checked — for the
   APIs needed, and record the citations.
2. Keep the key on the server: the client never sees it. If the
   provider needs a client key, restrict it to the site's origin
   and to the APIs it needs.
3. Debounce the search box and cache the results: a lookup the
   user already made is not bought again.
4. Handle the failures: the address that does not geocode, the
   ambiguous place, the quota reached — each with what the user
   sees and what is logged.
5. Count the usage: the calls per day against the budget, with an
   alert before the budget is hit.

## Outputs

- The maps integration: geocoding, places, display, all working.
- The key rules and the usage count, written where the team can
  find them.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The key in the client is fine." | A key in the client is a key anyone can take and spend. It lives on the server. |
| "Geocoding is always right." | Geocoding is usually right, and wrong in exactly the cases the user notices — the new street, the same name in two cities. |
| "Debounce is a nice-to-have." | Without it, every keystroke is a paid call, and the bill is the nice-to-have that was skipped. |
| "We will watch the usage later." | Later is when the bill arrives. The count is part of the integration. |

## Red flags

- A key visible in client code or a public repo.
- A key with no origin or API restriction.
- A search box that calls the API on every keystroke.
- An ambiguous place resolved silently to the first result.
- No usage count against the budget.

## Golden run

- **Input:** the loans service needs an address lookup for
  branch selection: geocode the address, show the nearest branch
  on a map.
- **Expected output:** the key lives server-side, the search is
  debounced and cached, an ambiguous address asks the user to
  choose, and usage is counted.
- **Pass criteria:** key never in the client; ambiguous results
  ask, not guess; usage counted against budget.
- **Cost:** medium — one provider, three uses, one usage count.
- **Context:** ~852 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] The key lives on the server, restricted in scope.
- [ ] Search is debounced and results are cached.
- [ ] Ambiguous places ask the user instead of guessing.
- [ ] Failures have a user message and a log line.
- [ ] Usage is counted against the budget.
