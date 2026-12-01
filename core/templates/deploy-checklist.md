<!--
When to use: for every deploy of a service — copy it, fill it in before the deploy, and mark each step as it runs.
When not to use: as a record written after the deploy; the checklist is written before, and marked during.
-->

# Deploy checklist — <service> <version>

- **Deploy date:** <YYYY-MM-DD>
- **Artefact:** <image tag / build id / commit>
- **Owner:** <name>

## Gates (all must be green before the deploy starts)

- [ ] Code-review verdict is APPROVED.
- [ ] Full test suite passes.
- [ ] Shield gate is green, or a written, dated, owned exception covers it.
- [ ] Release checklist is complete.
- [ ] Environment audit is green for this target.

## Steps

- [ ] Production artefact built from the reviewed commit or tag: <artefact>
- [ ] Migrations run, before the traffic switch: <list, each with its result>
- [ ] Traffic switched, in order: <steps, one service at a time>
- [ ] Live check run (health, pages, login, metric): <result>
- [ ] Rollback plan on hand, last good version named: <version>

## Record

- [ ] Deploy recorded: version, time, artefact, migration results, live-check result.
- [ ] Marked checklist filed with the release record.

## If a step fails

Stop at that step. Do not continue past a failed gate — the rollback-plan
skill takes over from the marked checklist.

