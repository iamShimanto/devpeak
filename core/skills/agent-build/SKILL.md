---
name: agent-build
description: Build one agent — the loop, the tools it may call, the memory it keeps, and the rules for when it stops or asks a human; use it when a job needs an agent instead of a script.
invoked-by: both
cost: high
---

## Purpose

An agent is a loop with tools and a stop rule: it reads, it acts, it checks, and it stops — either because the job is done, or because it must ask a human. Agent-build designs that loop before any code: what the agent may do, what it may never do, and the exact conditions under which it stops, so an agent never runs in circles and never acts outside its bounds.

The stop rule is the whole skill. An agent without a stop rule is a loop that bills until someone notices; the stop conditions are written first, and the agent is tested against them.

## Inputs

- The job: what the agent must achieve, and how success is recognised.
- The tools it may call, defined by the agent-tools skill.
- The stop rules: done, stuck, and ask-a-human.
- The memory it keeps, and what it must never remember.

## Steps

1. Write the agent spec from the agent-spec template: the job, the tools, the stop rules, and the things it must never do.
2. Design the loop: read, plan, act, check — and the check that says whether the last action moved the job forward.
3. Define the tools with the agent-tools skill: each tool's input, output, and failure, and the tools the agent may not call.
4. Wire the memory: what the agent keeps between steps, and the memory-etiquette rule — no secrets, no credentials, no personal data.
5. Set the handoff with the agent-handoff skill: when the agent escalates to a human, and what it hands over when it does.
6. Test the agent against its stop rules: a job that finishes, a job that gets stuck, and a job that must ask a human — each one observed.

## Outputs

- An agent spec with the loop, the tools, and the stop rules.
- A loop that stops on done, on stuck, and on ask-a-human.
- Tests showing all three stops, observed.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The agent will know when it is done." | An agent does not know; the done condition is written down, and the loop checks it after every action. |
| "A stuck agent will just keep trying." | A stuck agent that keeps trying is a bill that keeps growing; the stuck rule stops it, and the handoff takes over. |
| "Tools can be added as the agent needs them." | A tool added mid-run is a capability nobody reviewed; the tools are defined before the loop starts. |

## Red flags

- No written stop rule, or a stop rule that was never tested.
- A tool the agent may call that was never defined.
- An agent that remembers a secret or a credential.
- A loop with no check that the last action moved the job forward.
- No handoff — a stuck agent has nowhere to go.

## Golden run

- **Input:** A research agent: given a library name, find its current official docs, check the version, and report back — or say it cannot find them.
- **Expected output:** An agent that finds the docs and reports them, stops when the docs are not found, and asks a human when the version is ambiguous — all three observed.
- **Pass criteria:** The done case finishes, the not-found case stops, and the ambiguous case asks a human.
- **Cost:** high — spec, loop, tools, stop rules, and the three observed stops.
- **Context:** ~954 tokens to load the full skill; ~43 tokens descriptions-first.

## Done means

- [ ] The job, the tools, and the stop rules are written in the spec.
- [ ] The loop checks after every action whether the job moved forward.
- [ ] The agent stops on done, on stuck, and on ask-a-human — each tested.
- [ ] No tool is called that was not defined first.
- [ ] The memory keeps nothing the etiquette rule forbids.
- [ ] The spec came from the agent-spec template.
