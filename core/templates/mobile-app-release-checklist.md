<!--
When to use: for a release to the stores — copy it, run it in order, and record every stage and decision.
When not to use: for an internal build; a build that never reaches users does not need a staged rollout.
-->

# App release checklist — <app> <version>

## Gates (all green before the upload)

- [ ] Tests green, including the mobile tests.
- [ ] Shield clean.
- [ ] Store listing current.
- [ ] Rollback version named: <previous version>

## Changelog

- What changed: <from what actually changed>

## Rollout

| Stage | Share | Signals | Decision |
| --- | --- | --- | --- |
| 1 | 5% | <crash rate, support inbox> | <advance / stop> |
| 2 | 25% | <crash rate, support inbox> | <advance / stop> |
| 3 | 100% | <crash rate, support inbox> | <done> |

- Stop number: <the crash rate that stops the rollout>

## Rollback

- Previous version: <version>
- How it reaches users: <the rehearsed path>

## Record

- Version: <version>
- Stages and decisions: <filled in as the rollout runs>
