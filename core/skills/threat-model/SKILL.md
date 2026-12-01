---
name: threat-model
description: "Model the threats for one feature: assets, actors, entry points, mitigations, and accepted residual risk; use it before building a feature that touches auth, money, secrets or user data."
invoked-by: both
cost: high
---

## Purpose

A threat model reads one feature the way an attacker would: what is worth taking, who can reach it, and what stops them. It lists every asset, every actor who can touch it, and every way in — then decides, per threat, whether to prevent it, detect it, or accept it in writing. A feature touching auth, money, secrets, or user data is not built without one: the threats found at design time are cheap; the same threats found in production are incidents.

## Inputs

- The feature and its spec: what it does, what data it holds, who uses it.
- The data model: every field the feature reads or writes, and who owns each record.
- The trust boundaries: what the feature trusts, and what it must never trust.
- The security rules and the PeakShield policy for the project.

## Steps

1. List every asset the feature touches and what each is worth — data, money, accounts, access.
2. List every actor: the user, the admin, the service itself, and the attacker. An actor nobody named is the one who gets in.
3. Map every entry point: every input, every route, every file, every integration. Each entry point is a way in.
4. For each entry point, name what can go wrong: impersonation, tampering, denial, disclosure, or privilege gain. Write the threat down, not just the happy path.
5. Decide the mitigation per threat: prevent it, detect it, or accept it. A threat with no decision is a threat left open.
6. Write every accepted risk down with its owner and its reason. An accepted risk nobody owns is a risk nobody watches.
7. Hand the model to security-review and to the technical director with the spec, before building starts.

## Outputs

- A threat model: assets, actors, entry points, threats, mitigations, accepted risks with owners.
- A list of mitigations the build must include, in the order they are built.
- Accepted risks in writing, each with an owner.

## Executable review

The model is not only read — it is parsed. A threat model written
for an example lives in `THREAT-MODEL.md` in the format of the
threat-model template (`core/templates/threat-model.md`): Assets,
Actors, Entry points, and a Threats table where every row carries
a mitigation or an accepted risk naming an owner. `python3
scripts/peak_security.py review --example <name>` parses it and
fails the example (check C3) when a threat has neither. A model the
review cannot parse is a model nobody checked.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The feature is internal, so nobody attacks it." | Internal features are reached through the same network, the same accounts, and the same mistakes. |
| "We will add security later." | Later means after the data model is set and the routes are written — when a fix costs ten times more. |
| "Nobody would bother attacking this." | Attackers automate; a feature is attacked because it is reachable, not because it is interesting. |

## Red flags

- An asset with no actor who can reach it named.
- A threat with neither a mitigation nor a written accepted risk.
- An input the model calls trusted without a check.
- An admin route with no role check.
- An accepted risk with no owner.

## Golden run

- **Input:** a loan feature: members apply, staff approve, money moves; plus its spec and data model.
- **Expected output:** assets and actors listed, entry points mapped, the threat that any signed-in user can read any loan named with its fix (an ownership check), and the remaining risks accepted in writing with owners.
- **Pass criteria:** every asset names its actors, every entry point names its threats, every threat has a mitigation or a written accepted risk with an owner.
- **Cost:** high — one full feature read plus threat walk.
- **Context:** ~1098 tokens to load the full skill; ~46 tokens descriptions-first.

## Done means

- [ ] Every asset listed with what it is worth.
- [ ] Every actor listed, attacker included.
- [ ] Every entry point mapped.
- [ ] Every threat has a mitigation or a written accepted risk with an owner.
- [ ] Mitigations handed to the build in build order.
- [ ] Model handed to security-review and the technical director before building.
