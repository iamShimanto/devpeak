# Environment and secrets

Every environment — local, staging, production — runs from the same code and different configuration. These rules keep that configuration honest.

## The example file

- Every project ships an `.env.example` that lists each variable the app needs, with a clearly fake placeholder value — never a real one.
- Why: the example file is how a new developer knows what to set, without anyone having to send a secret over chat.
- The example file is always complete. If the code reads a variable that the example does not list, the code is wrong, not the example.
- Why: a missing variable is discovered at the worst moment — on a fresh machine, during a deploy, or by a new teammate who has no idea what to set.

## Real values never committed

- Real values are never committed: no production keys, no staging passwords, no real tokens in any file that enters the repository.
- Why: anything committed is copied to every clone and every backup. A real value in the repo is a real value in the wild.
- Configuration files that hold real values are ignored by version control, and the ignore rule is checked, not assumed.

## Per-environment config

- Each environment has its own configuration, loaded by name: development, staging, production. No environment reads another environment's file by accident.
- Why: the classic outage is staging config running in production, or the reverse. The environment name is the guardrail.
- No defaults that work in production by accident. A missing variable fails loudly at startup, rather than falling back to a development value that happens to work.
- Why: a quiet fallback hides a broken deploy. The app looks healthy while it talks to the wrong database or skips a required check.
- Validate all configuration at startup. If a required variable is missing or malformed, the app refuses to start and says which variable is wrong.
