---
name: data-dictionary
description: Write and keep the data dictionary for one project — every table and field, what it means, who owns it, and what it must never hold; use it when a project gains a table and whenever a field changes meaning.
invoked-by: both
cost: low
---

## Purpose

A field nobody defined is a field everybody guesses at, and two teams guessing differently is how a `status` ends up meaning three things in three queries. The data dictionary is the one written record of what every table and field means, where each value comes from, who owns the meaning, and what the field must never hold. This skill writes and keeps that record for one project — one domain at a time, in the same change that changes the field.

The dictionary is not a dump of the schema. The schema says a field is `varchar(20)`; the dictionary says it is the loan's lifecycle state, that `active` means money is still owed, and that only the lending team may change what `active` means. It also names the sensitive fields and the masking rule, so a reader knows what must never be logged or exported in full.

The neighbours draw the boundary of this skill. schema-design writes the tables; the dictionary documents what each field means, and a table designed without a dictionary entry is a table nobody can read correctly. data-quality checks the values against the rules; the dictionary defines those rules, and quality proves they hold.

## Inputs

- The current schema for the domain: tables, fields, types, constraints.
- The owner of each field's meaning — a person or a role, not a team.
- The data-dictionary template from core/templates/data-dictionary.md.
- The spec or the people who know what each field actually means.

## Steps

1. Pick one domain — billing, lending, users — and list its tables. A dictionary that tries to cover the whole database in one run is never finished; one domain per run is.
2. For each table, write one row per field: name, type, meaning in plain language, source (user input, another system, computed, generated), and owner. A field whose meaning cannot be written in one plain sentence is a field whose meaning is not agreed yet — find the person who knows before writing it down.
3. Write the enums and codes: every value a coded field may hold, what each means, and which values are retired. A retired code stays listed with "(retired)" — old rows still carry it, and a reader meeting it needs to know it is dead.
4. Write the derived fields with their formulas and when they are recalculated — `total = principal + interest - repaid`, recalculated on every payment. A derived field without a formula is a number nobody can reproduce.
5. Name the sensitive fields: what is sensitive, why, who may read it, and the masking rule — `•••• 4821` outside the owner's own view. Anything that must never be logged or exported is written here, not discovered in a breach.
6. Write the "must never hold" list: secrets, plain-text passwords, full card numbers, personal data the spec never asked for. A field that must never hold a value is a rule, and the dictionary is where the rule lives.
7. Check the dictionary against the live schema: every field in the tables is listed, and every listed field still exists. A field in the schema but not the dictionary is undocumented; a field in the dictionary but not the schema is stale — fix both now.
8. Save it from the data-dictionary template and update it in the same change that changes a field — never as a later cleanup. A dictionary updated a month after the change is a dictionary that lied for a month.

## Outputs

- One data dictionary for the domain, from the template: every table and field, meaning, source, and owner.
- The enums and codes, including retired values.
- The derived-field formulas and their recalculation rule.
- The sensitive fields with their masking rule, and the must-never-hold list.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| The schema is self-documenting, the names say it all | A name says what a field is called, not what it means — `status` has meant three different things in three queries |
| The dictionary can be written later, after the build | Later never comes, and every reader in between guesses — the dictionary is written in the same change as the field |
| Retired codes can be deleted from the list | Old rows still carry the retired code; deleting it from the list makes those rows unreadable |
| Only engineers read the dictionary, plain language is wasted | Support, auditors, and the next engineer all read it — plain language is what makes it true for them too |

## Red flags

- A field exists in the schema with no dictionary entry.
- A dictionary entry exists for a field the schema no longer has.
- A coded field lists values but not what each one means.
- A derived field has no formula and no recalculation rule.
- A sensitive field has no masking rule, or its readers are unnamed.
- The dictionary was last updated weeks after the field it describes changed.

## Golden run

- **Input:** the lending domain has two tables, `loans` (1.4 million rows) and `payments`, and the `loans.status` field holds `active`, `repaid`, `defaulted`, and a retired `written_off` on 3,900 old rows; nobody has written down what `active` means.
- **Expected output:** a dictionary for the lending domain covering both tables field by field, `status` defined with all four values including `written_off (retired)`, the `total_due` formula, `borrower_national_id` marked sensitive with its masking rule, and a must-never-hold list.
- **Pass criteria:** every field has a meaning, a source, and an owner; every code value is defined; the retired code is kept and marked; the sensitive field has a masking rule; no schema field is missing from the dictionary.
- **Cost:** low — one written dictionary for one domain, no code.
- **Context:** ~1646 tokens to load the full skill; ~51 tokens descriptions-first.

## Done means

- [ ] One domain's tables are covered, field by field, in the template.
- [ ] Every field has a meaning in plain language, a source, and a named owner.
- [ ] Every coded field lists each value and what it means, retired values included.
- [ ] Every derived field has its formula and its recalculation rule.
- [ ] Every sensitive field has its readers and its masking rule.
- [ ] The must-never-hold list covers secrets, passwords, and unasked-for personal data.
- [ ] The dictionary matches the live schema — nothing missing, nothing stale.
- [ ] The dictionary is updated in the same change as any field it describes.
