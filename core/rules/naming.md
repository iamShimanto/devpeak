# Naming

Names are the cheapest documentation there is. A good name tells the next reader what a thing is and what it does, without them having to open it.

## Names say what things are

- Name things after what they are or do, in plain words: `chargeCustomer`, not `doThing2`; `unpaidInvoices`, not `data`; `sendWelcomeEmail`, not `process`.
- Why: a reader should understand the code without running it. A vague name forces every reader to reverse-engineer the intent from the body.
- If you cannot name a function in plain words, you do not yet understand what it does. Split it or rethink it before naming it.

## No guessing games

- No abbreviations a new reader must guess. `cust`, `mgr`, `util`, and `tmp` are not names; they are puzzles.
- Why: the person who wrote the abbreviation knows what it means. Everyone else — including the author in six months — has to guess, and guesses are wrong half the time.
- Use the project's agreed casing per language and stick to it. Do not mix styles in one file, and do not invent a new style in one module.

## File names

- Files are named by the job they do, not by build order. `invoice-service.ts` says what it is; `part-2.ts` says nothing.
- Why: build order changes, and a file named after its position becomes a lie the moment the order changes. The job is the stable truth.
- A file holds one thing: one module's service, one component, one set of rules. A file that holds three unrelated things needs a better name — which usually means it needs to be three files.
