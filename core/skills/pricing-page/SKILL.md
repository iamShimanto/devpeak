---
name: pricing-page
description: Build or fix one pricing page — the plans, the prices, and what each plan actually includes — so a buyer can choose without asking; use it when pricing changes or buyers keep asking what is included.
invoked-by: model
cost: medium
---

## Purpose

A pricing page is where a buyer decides. If they cannot tell what
each plan includes, or what the price actually buys, they leave —
or they ask support, which is the same failure with a human
attached. This skill builds the page so the choice is obvious:
the plans side by side, the differences named, the price honest,
and the next step one click away.

It writes the page for the buyer, not for the seller: the buyer
cares what they get, what it costs, and what happens when they
outgrow it.

## Inputs

- The plans: name, price, and exactly what each includes.
- The buyer: who buys, and what they compare before choosing.
- The edge cases: trials, upgrades, downgrades, cancellation,
  and what happens when a limit is hit.

## Steps

1. List every plan with exactly what it includes — features,
   limits, and support — in the same shape for every plan, so
   the buyer can compare line by line.
2. Name the differences that decide the choice, and say them
   plainly. A difference hidden in a footnote is a difference
   the buyer finds after paying.
3. Write the price honestly: what is charged, how often, and what
   costs extra. A price with a surprise is a refund waiting to
   happen.
4. Write the edges: the trial, the upgrade, the downgrade, the
   cancellation, and what happens at the limit — before the buyer
   asks.
5. Test the page as a buyer: can they choose a plan, see the
   price, and start, without asking anyone anything?

## Outputs

- The pricing page, testable by a buyer alone.
- The list of questions buyers still ask, for the FAQ.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Contact us for pricing." | Contact us is a buyer lost. A price the buyer can see is a buyer who can decide. |
| "The plans are obvious." | Obvious to the seller is not obvious to the buyer, who is comparing three vendors at once. |
| "The fine print covers it." | Fine print covers the seller. The buyer reads the table — and the table must be true. |
| "Upgrades are handled by support." | Handled by support is a buyer who must ask before they can grow. The page should say how. |

## Red flags

- A plan with features listed that it does not include.
- A price that hides what costs extra.
- An upgrade, downgrade, or cancellation path the page does not name.
- A buyer who cannot choose without asking someone.

## Golden run

- **Input:** the loans service sells three plans; the middle plan
  hides its document limit in a footnote, and the page never says
  what happens at the limit.
- **Expected output:** the page lists the limit in the table,
  names what happens at the limit, and states the upgrade path.
- **Pass criteria:** every plan comparable line by line; price
  honest; edges named; a buyer can choose alone.
- **Cost:** medium — one plan list, one page, one buyer test.
- **Context:** ~860 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every plan lists exactly what it includes, in the same shape.
- [ ] The price is honest, including what costs extra.
- [ ] Trial, upgrade, downgrade, and cancellation are named.
- [ ] A buyer can choose and start without asking anyone.
