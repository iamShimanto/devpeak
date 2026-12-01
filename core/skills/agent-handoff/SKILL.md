---
name: agent-handoff
description: Hand work from one agent to another, or to a human — with the state, the evidence, and the next step, so nothing is lost in the move; use it when an agent stops, escalates, or finishes a leg.
invoked-by: both
cost: medium
---

## Purpose

An agent that stops mid-job and hands over nothing is a job that starts again from zero. Agent-handoff makes the move complete: the state so far, the evidence gathered, the decisions made, and the next step — so the next agent, or the human, continues from where the work stopped instead of from the beginning.

The escalation is the case that matters most. An agent that cannot proceed must say so clearly, with what it tried and what it needs — an agent that quietly guesses instead of escalating is an agent that invents the answer.

## Inputs

- The work so far: state, evidence, and decisions.
- The next step, and who takes it.
- The escalation rule: when the agent asks a human instead of continuing.
- The handover format the project uses — the handover template.

## Steps

1. Write the handover from the handover template: goal, state, what is done, what is half done, and the next step.
2. Include the evidence: the sources, the test results, and the decisions — with the reasons, so the next agent does not re-decide them.
3. Name the open risks and who owns them; a risk with no owner is a risk nobody watches.
4. Apply the escalation rule: when the agent is stuck, uncertain, or about to act outside its bounds, it hands over to a human — with what it tried and what it needs.
5. Check the handover by reading it as the receiver: could the next agent start from this note alone, without asking the first agent anything?
6. Record the handover in the project, so the chain of work can be followed later.

## Outputs

- A handover naming the goal, the state, the evidence, and the next step.
- An escalation that says what was tried and what is needed.
- A recorded chain the work can be followed through.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The next agent can read the chat history." | Chat history is not a handover; a handover names the state, the evidence, and the next step, and it can be read alone. |
| "Escalating is admitting the agent failed." | Escalating is the agent working correctly; guessing instead of escalating is the failure. |
| "The handover can be short, the details are in the code." | The details in the code do not say what was decided or why; the handover carries the decisions and their reasons. |

## Red flags

- A handover that names no next step.
- Evidence missing — the next agent must re-gather it.
- An open risk with no owner.
- An agent that guessed instead of escalating.
- A handover that only makes sense to the agent that wrote it.

## Golden run

- **Input:** A research agent that could not find the official docs for a library, handing over to a human.
- **Expected output:** A handover naming the library, the sources checked, the versions found, the next step, and the question for the human.
- **Pass criteria:** The human can act from the handover alone, without asking the agent anything.
- **Cost:** medium — handover, evidence, escalation, and the receiver check.
- **Context:** ~916 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The handover names the goal, the state, and the next step.
- [ ] The evidence is included with the reasons for the decisions.
- [ ] Every open risk has an owner.
- [ ] The escalation says what was tried and what is needed.
- [ ] The handover reads alone, without the chat history.
- [ ] The handover came from the handover template.
