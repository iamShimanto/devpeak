# Admin and config

The admin UI is how a site is run. If changing a setting needs a code change and a redeploy, the site is not finished — the person running it is locked out of their own product.

## Every setting changeable from admin

- Every site-facing setting is changeable from the admin UI: content, prices, feature flags, contact details, SEO fields, and appearance choices.
- Why: the person running the site should not need a developer to change a headline. A setting that needs a redeploy is a setting the team will avoid changing, and the site goes stale.
- Admin changes take effect without a redeploy. A content edit is saved, and the site shows it.
- Why: a redeploy for a typo is slow, risky, and unnecessary. The deploy pipeline is for code; content should never have to ride in it.

## Config validated at startup

- Configuration is validated at startup: every required value present, every value in range, every connection reachable. If something is wrong, the app refuses to start and says what is wrong.
- Why: a bad value discovered at startup is a five-minute fix. The same bad value discovered at midnight, when a user hits the broken path, is an outage.
- Config lives in one place, named clearly, and is documented: what each value does, what values are allowed, and what happens when it changes.
- Why: config scattered across files and hardcoded in code cannot be reviewed, cannot be audited, and will be changed in the wrong place.
- Admin actions are logged: who changed what, and when. The log is how a bad change is found and undone.
