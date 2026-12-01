<!--
When to use: before every deploy — copy it, name the last good version, and file it with the release record.
When not to use: as a plan written during an outage; the plan is written before, when the thinking is clear.
-->

# Rollback plan — <service> <version>

- **Deploy:** <version> over <last good version>
- **Decider:** <name — the person who calls the rollback>
- **Trigger:** <evidence — failed live check, error rate over the line, missing dependency>
- **Time budget:** <minutes for the whole rollback>

## Last good version

- **Version:** <version>
- **Artefact:** <image tag / build id / commit>
- **Where it lives:** <registry / directory>

## Steps (in order)

1. **Stop the bad version** — <how, owner: <name>> — proof: <what shows it stopped>
2. **Restore the good version** — <how, owner: <name>> — proof: <what shows it is running>
3. **Reverse the migrations** — <each migration and its reversal, owner: <name>> — proof: <what shows the data is back>
4. **Prove the service works** — health-check + deploy-verification, owner: <name> — proof: <health answer naming the good version>

## After

- [ ] Rollback recorded: version restored, time taken, and what the deploy failure was.
- [ ] Postmortem scheduled within days.

## Rehearsal

- **Rehearsed:** <date, or walked through with the team on <date>>
- **Result:** <what worked, what was slow, what changed>

